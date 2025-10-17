from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.authentication import TokenAuthentication
from drf_yasg.utils import swagger_auto_schema
from .models import Tarologist, Topic, Question
from .serializers import TarologistSerializer, TopicSerializer, QuestionSerializer, CreateQuestionSerializer
from .tasks import generate_question_answer_sync, send_answer_notification
from django.utils import timezone

# ------------------------------
# List all tarologists
# ------------------------------
@swagger_auto_schema(method='get', responses={200: TarologistSerializer(many=True)})
@api_view(['GET'])
@permission_classes([AllowAny])
def tarologists(request):
    queryset = Tarologist.objects.all()
    serializer = TarologistSerializer(queryset, many=True)
    # Trim description to the first sentence
    for t in serializer.data:
        desc = t.get("description", "")
        if desc:
            t["description"] = desc.split(".")[0] + "."
    return Response(serializer.data)


# ------------------------------
# List all topics
# ------------------------------
@swagger_auto_schema(method='get', responses={200: TopicSerializer(many=True)})
@api_view(['GET'])
@permission_classes([AllowAny])
def topics(request):
    queryset = Topic.objects.all()
    serializer = TopicSerializer(queryset, many=True)
    return Response(serializer.data)


# ------------------------------
# Create a new question
# ------------------------------
@swagger_auto_schema(method='post', request_body=CreateQuestionSerializer)
@api_view(['POST'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def create_question(request):
    user = request.user
    serializer = CreateQuestionSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data

    tarologist = get_object_or_404(Tarologist, id=data['tarologist'])
    topic = get_object_or_404(Topic, id=data['topic'])
    question_text = data['question_text']

    profile_data = {
        "name": getattr(user, "first_name", ""),
        "place": getattr(user, "place_of_birth", ""),
        "birth_date": getattr(user, "birth_date", ""),
    }

    # ----------------------
    # Создаем вопрос без списания баланса
    # ----------------------
    question = Question.objects.create(
        user=user,
        tarologist=tarologist,
        topic=topic,
        question_text=question_text,
        created_at=timezone.now(),
        status='pending'
    )

    # ----------------------
    # Генерация ответа через OpenAI
    # ----------------------
    try:
        answer_text = generate_question_answer_sync(question.id, profile_data)
        question.answer_text = answer_text
        question.ready_at = calculate_ready_at(tarologist.level)
        question.status = 'ready'
        question.save()

        # ----------------------
        # Списание баланса или бесплатного вопроса только после успеха
        # ----------------------
        if user.free_questions > 0:
            final_price = 0
            user.free_questions -= 1
        else:
            LEVEL_MULTIPLIERS = {"junior": 1.0, "middle": 1.3, "senior": 1.6}
            multiplier = LEVEL_MULTIPLIERS.get(tarologist.level, 1.0)
            final_price = int(topic.price * multiplier)
            if user.balance < final_price:
                # Удаляем вопрос, если не хватает средств
                question.delete()
                return Response({"error": "Недостаточно средств"}, status=403)
            user.balance -= final_price
        user.save()

    except Exception as e:
        # Если генерация ответа сломалась, удаляем вопрос и возвращаем ошибку
        question.delete()
        return Response({"error": f"Ошибка при создании вопроса: {e}"}, status=500)

    # ----------------------
    # Отправка уведомления через Celery к ready_at
    # ----------------------
    try:
        send_answer_notification.apply_async((question.id,), eta=question.ready_at)
    except Exception as e:
        print(f"⚠️ Celery не запущен, уведомление не отправлено: {e}")

    question_serializer = QuestionSerializer(question)
    return Response({
        "question": question_serializer.data,
        "charged_price": final_price
    })

# ------------------------------
# Get a specific question by ID
# ------------------------------
@swagger_auto_schema(method='get', responses={200: QuestionSerializer})
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_question(request, qid):
    question = get_object_or_404(Question, id=qid, user=request.user)
    serializer = QuestionSerializer(question)
    return Response(serializer.data)


# ------------------------------
# Get the last 5 questions from all users
# ------------------------------
@swagger_auto_schema(method='get', responses={200: QuestionSerializer(many=True)})
@api_view(['GET'])
def latest_questions(request):
    questions_qs = Question.objects.select_related('user', 'tarologist', 'topic').order_by('-created_at')[:5]
    questions_list = []

    for q in questions_qs:
        questions_list.append({
            "id": q.id,
            "user_name": q.user.first_name or q.user.username,
            "tarologist": q.tarologist.name,
            "topic": q.topic.name if q.topic else None,
            "question_text": q.question_text,
            "created_at": q.created_at,
        })

    return Response(questions_list)
