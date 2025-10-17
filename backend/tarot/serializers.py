from rest_framework import serializers
from .models import Tarologist, Topic, Question

# ------------------------------
# Tarologist
# ------------------------------
class TarologistSerializer(serializers.ModelSerializer):
    rating = serializers.FloatField(read_only=True)
    likes = serializers.IntegerField(read_only=True)
    dislikes = serializers.IntegerField(read_only=True)

    class Meta:
        model = Tarologist
        fields = ['id', 'name', 'description', 'avg_response_minutes', 'level', 'rating', 'likes', 'dislikes']

# ------------------------------
# Topic
# ------------------------------
class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = ['id', 'name', 'price']

# ------------------------------
# Question (для отображения)
# ------------------------------
class QuestionSerializer(serializers.ModelSerializer):
    tarologist = TarologistSerializer(read_only=True)
    topic = TopicSerializer(read_only=True)

    class Meta:
        model = Question
        fields = ['id', 'user', 'tarologist', 'topic', 'question_text', 'answer_text', 'status', 'created_at', 'ready_at', 'instruction']
        read_only_fields = ['answer_text', 'status', 'ready_at']

# ------------------------------
# Question (для создания)
# ------------------------------
class CreateQuestionSerializer(serializers.Serializer):
    tarologist = serializers.IntegerField()
    topic = serializers.IntegerField()
    question_text = serializers.CharField(max_length=2000)
