from rest_framework import serializers
from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ['id', 'user', 'amount', 'questions_count', 'status', 'payment_id', 'created_at', 'updated_at']
        read_only_fields = ['id', 'status', 'payment_id', 'created_at', 'updated_at', 'user']
