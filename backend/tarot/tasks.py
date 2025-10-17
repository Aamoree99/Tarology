# tarot/tasks.py
import random
from celery import shared_task
from django.utils import timezone
from datetime import timedelta, time
from django.core.mail import send_mail
from .models import Question
from openai import OpenAI
from django.conf import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)
# ------------------------------
# Асинхронная отправка уведомления
# ------------------------------
@shared_task
def send_answer_notification(question_id):
    try:
        question = Question.objects.get(id=question_id)
        user_email = question.user.email
        subject = f"Ваш ответ от таролога {question.tarologist.name} готов!"
        message = f"Ваш вопрос: {question.question_text}\n\nОтвет: {question.answer_text}"
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user_email])
    except Question.DoesNotExist:
        print(f"⚠️ Вопрос #{question_id} не найден. Уведомление не отправлено.")

# ------------------------------
# Синхронная генерация ответа
# ------------------------------
# ------------------------------
# Синхронная генерация ответа
# ------------------------------
def generate_question_answer_sync(question_id, profile_data):
    question = Question.objects.get(id=question_id)
    tarologist = question.tarologist

    # Берём описание таролога как инструкцию
    instruction_text = tarologist.description or "Отвечай подробно и мягко."

    prompt = f"""
Ты таролог уровня {tarologist.get_level_display()}.
Инструкция: {instruction_text}
Пользователь: {profile_data['name']}, родился в {profile_data['place']} {profile_data['birth_date']}
Вопрос: {question.question_text}
"""

    # Новый API OpenAI
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Ты таролог, даёшь персональные советы."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7
    )

    answer_text = response.choices[0].message.content
    return answer_text


# ------------------------------
# Расчет ready_at
# ------------------------------
def calculate_ready_at(tarologist_level):
    LEVEL_RANGES = {
        "junior": (15, 45),    # минуты
        "middle": (30, 120),
        "senior": (60, 240),
    }
    min_wait, max_wait = LEVEL_RANGES.get(tarologist_level, (15, 45))
    wait_minutes = random.randint(min_wait, max_wait)
    ready_time = timezone.now() + timedelta(minutes=wait_minutes)

    # рабочее время 09:00-22:00
    start_work = time(9, 0)
    end_work = time(22, 0)
    if not (start_work <= ready_time.time() <= end_work):
        ready_time = ready_time.replace(hour=9, minute=0, second=0, microsecond=0)
        if timezone.now().time() > end_work:
            ready_time += timedelta(days=1)
    return ready_time
