"""Quiz URL Configuration"""

from django.contrib import admin
from django.urls import path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.quiz_list, name="quiz_list"),
    path("quizzes/<int:quiz_id>/", views.quiz_detail, name="quiz_detail"),
    path("quizzes/<int:quiz_id>/take/", views.take_quiz, name="take_quiz"),
    path(
        "quizzes/<int:quiz_id>/result/<int:attempt_id>/",
        views.quiz_result,
        name="quiz_result",
    ),
    path("quizzes/<int:quiz_id>/leaderboard/", views.leaderboard, name="leaderboard"),
]
