from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('register/', views.register_user, name='register_user'),
    path('login/', views.login_user, name='login_user'),
    path('logout/', views.logout_user, name='logout_user'),

    # User profile
    path('me/', views.get_user_profile, name='get_user_profile'),
    path('update_profile/', views.update_user_profile, name='update_user_profile'),

    # User questions history
    path('questions/history/', views.get_user_questions, name='get_user_questions'),

    # Utilities
    path('check_unique/', views.check_user_unique, name='check_user_unique'),
    path('policy/', views.get_privacy_policy, name='get_privacy_policy'),
    path('terms/', views.get_terms_of_service, name='get_terms_of_service'),
]
