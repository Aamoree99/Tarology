from django.urls import path
from . import views

urlpatterns = [
    # List all tarologists
    path('tarologists/', views.tarologists, name='tarologists'),

    # List all topics
    path('topics/', views.topics, name='topics'),

    # Create a new question
    path('questions/', views.create_question, name='create-question'),

    # Get a specific question by ID
    path('questions/<int:qid>/', views.get_question, name='get-question'),

    # Get the last 5 questions from all users
    path('questions/latest/', views.latest_questions, name='latest-questions'),
]
