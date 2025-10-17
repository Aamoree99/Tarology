from drf_spectacular.utils import extend_schema
from rest_framework import permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import Order
from .serializers import OrderSerializer
from django.views.decorators.csrf import csrf_exempt

@extend_schema(
    request=OrderSerializer,
    responses=OrderSerializer,
    description="Создание заказа пользователем"
)
@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def create_order(request):
    user = request.user
    data = request.data
    amount = data.get('amount')
    questions_count = data.get('questions_count', 0)

    if not amount:
        return Response({"error": "Amount is required"}, status=400)

    order = Order.objects.create(
        user=user,
        amount=amount,
        questions_count=questions_count,
        status="pending"
    )

    serializer = OrderSerializer(order)
    return Response(serializer.data)


@extend_schema(
    request=None,
    responses=None,
    description="Вебхук платежной системы"
)
@csrf_exempt
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def payment_webhook(request):
    payload = request.data
    payment_id = payload.get('payment_id')
    status = payload.get('status')

    if not payment_id or not status:
        return Response({"error": "Invalid webhook data"}, status=400)

    try:
        order = Order.objects.get(payment_id=payment_id)
    except Order.DoesNotExist:
        return Response({"error": "Order not found"}, status=404)

    if status == "paid":
        order.status = "paid"
        order.save()
        order.user.balance += order.amount
        order.user.free_questions += order.questions_count
        order.user.save()
    elif status == "cancelled":
        order.status = "cancelled"
        order.save()

    return Response({"success": True})
