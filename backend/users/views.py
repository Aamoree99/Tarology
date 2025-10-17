from django.contrib.auth.hashers import make_password
from django.core.paginator import Paginator
from django.conf import settings
from django.utils import timezone
from django.contrib.auth import authenticate, login, logout

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

from drf_yasg.utils import swagger_auto_schema

from .serializers import RegisterSerializer, LoginSerializer, UpdateProfileSerializer
from .models import User
from tarot.models import Question
import os, json


# ============================
# Register a new user
# ============================
@swagger_auto_schema(method='post', request_body=RegisterSerializer)
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    if User.objects.filter(username=data['username']).exists():
        return Response({"error": "User already exists"}, status=400)

    user = User.objects.create(
        username=data['username'],
        email=data.get('email', ''),
        first_name=data.get('name', ''),
        password=make_password(data['password']),
        birth_date=data.get('birthDate'),
        birth_time=data.get('birthTime'),
        birth_place=data.get('birthPlace', ''),
    )

    return Response({"message": "User created", "id": user.id}, status=201)


# ============================
# Login user and return user info
# ============================
@swagger_auto_schema(method='post', request_body=LoginSerializer)
@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    username_or_email = data['username']
    password = data['password']

    user_obj = User.objects.filter(username=username_or_email).first()
    if not user_obj:
        user_obj = User.objects.filter(email=username_or_email).first()

    if user_obj:
        user = authenticate(request, username=user_obj.username, password=password)
        if user:
            # создаём или получаем токен
            token, _ = Token.objects.get_or_create(user=user)

            questions_qs = Question.objects.filter(user=user).order_by('-created_at')
            now = timezone.now()
            questions_list = [
                {
                    "id": q.id,
                    "tarologist": q.tarologist.name,
                    "topic": q.topic.name if q.topic else None,
                    "question_text": q.question_text,
                    "status": q.status,
                    "created_at": q.created_at,
                    "ready_at": q.ready_at,
                    "answer_text": q.answer_text if q.ready_at and q.ready_at <= now else None
                }
                for q in questions_qs
            ]

            return Response({
                "message": "Login successful",
                "token": token.key,  # <- возвращаем токен вместо sessionid
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "balance": user.balance,
                    "free_questions": getattr(user, "free_questions", 0),
                    "questions": questions_list
                }
            })

    return Response({"error": "Invalid credentials"}, status=401)


# ============================
# Logout current user
# ============================
@swagger_auto_schema(method='post')
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_user(request):
    try:
        request.user.auth_token.delete()
    except:
        pass
    return Response({"message": "Logged out"})

# ============================
# Get paginated user questions history
# ============================
@swagger_auto_schema(method='get')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_questions(request):
    user = request.user
    page_number = request.GET.get("page", 1)
    questions_qs = Question.objects.filter(user=user).order_by('-created_at')

    paginator = Paginator(questions_qs, 5)
    page_obj = paginator.get_page(page_number)

    now = timezone.now()
    questions_list = [
        {
            "id": q.id,
            "tarologist": q.tarologist.name,
            "topic": q.topic.name if q.topic else None,
            "question_text": q.question_text,
            "status": q.status,
            "created_at": q.created_at,
            "ready_at": q.ready_at,
            "answer_text": q.answer_text if q.ready_at and q.ready_at <= now else None
        }
        for q in page_obj
    ]

    return Response({
        "page": page_obj.number,
        "total_pages": paginator.num_pages,
        "total_questions": paginator.count,
        "questions": questions_list
    })


# ============================
# Get current user profile (without questions)
# ============================
@swagger_auto_schema(method='get')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_profile(request):
    user = request.user
    return Response({
        "id": user.id,
        "username": user.username,
        "name": user.first_name,
        "email": user.email,
        "balance": user.balance,
        "free_questions": getattr(user, "free_questions", 0),
        "birth_date": str(user.birth_date) if user.birth_date else None,
        "birth_time": str(user.birth_time) if user.birth_time else None,
        "birth_place": user.birth_place or None,
    })

# ============================
# Update current user profile
# ============================
@swagger_auto_schema(method='post', request_body=UpdateProfileSerializer)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_user_profile(request):
    serializer = UpdateProfileSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    user = request.user
    if "birth_date" in data:
        user.birth_date = data["birth_date"]
    if "birth_time" in data:
        user.birth_time = data["birth_time"]
    if "birth_place" in data:
        user.birth_place = data["birth_place"]

    user.save()
    return Response({
        "message": "Profile updated",
        "user": {
            "username": user.username,
            "birth_date": str(user.birth_date) if user.birth_date else None,
            "birth_time": str(user.birth_time) if user.birth_time else None,
            "birth_place": user.birth_place,
        }
    })


# ============================
# Check if username or email is unique
# ============================
@swagger_auto_schema(method='post')
@api_view(['POST'])
@permission_classes([AllowAny])
def check_user_unique(request):
    field = request.data.get('field')
    value = request.data.get('value')

    if not field or not value:
        return Response({"error": "Missing field or value"}, status=400)

    if field not in ['username', 'email']:
        return Response({"error": "Invalid field"}, status=400)

    exists = User.objects.filter(**{field: value}).exists()
    return Response({"available": not exists})


# ============================
# Get privacy policy
# ============================
@swagger_auto_schema(method='get')
@api_view(['GET'])
@permission_classes([AllowAny])
def get_privacy_policy(request):
    json_path = os.path.join(settings.BASE_DIR, 'static', 'policy.json')
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return Response({"policy": data})
    except FileNotFoundError:
        return Response({"error": "Policy file not found"}, status=404)


# ============================
# Get terms of service
# ============================
@swagger_auto_schema(method='get')
@api_view(['GET'])
@permission_classes([AllowAny])
def get_terms_of_service(request):
    json_path = os.path.join(settings.BASE_DIR, 'static', 'terms.json')
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return Response({"terms": data})
    except FileNotFoundError:
        return Response({"error": "Terms file not found"}, status=404)
