"""Tests for django-quiz."""

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from quiz.models import Attempt, Choice, Question, Quiz


class QuizModelTests(TestCase):
    def test_quiz_str(self):
        quiz = Quiz.objects.create(title="Math Quiz")
        self.assertEqual(str(quiz), "Math Quiz")


class QuestionModelTests(TestCase):
    def test_question_str(self):
        quiz = Quiz.objects.create(title="Math Quiz")
        question = Question.objects.create(quiz=quiz, text="What is 2+2?", order=1)
        self.assertEqual(str(question), "What is 2+2?")


class ChoiceModelTests(TestCase):
    def test_choice_str(self):
        quiz = Quiz.objects.create(title="Math Quiz")
        question = Question.objects.create(quiz=quiz, text="What is 2+2?", order=1)
        choice = Choice.objects.create(question=question, text="4", is_correct=True)
        self.assertEqual(str(choice), "4")


class AttemptModelTests(TestCase):
    def test_attempt_str(self):
        user = User.objects.create_user(username="user1", password="pass")
        quiz = Quiz.objects.create(title="Math Quiz")
        attempt = Attempt.objects.create(user=user, quiz=quiz)
        self.assertIn("user1", str(attempt))


class QuizViewTests(TestCase):
    def test_quiz_list(self):
        Quiz.objects.create(title="Quiz 1", is_active=True)
        Quiz.objects.create(title="Quiz 2", is_active=False)
        response = self.client.get(reverse("quiz_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Quiz 1")
        self.assertNotContains(response, "Quiz 2")

    def test_quiz_detail(self):
        quiz = Quiz.objects.create(title="Math Quiz")
        response = self.client.get(reverse("quiz_detail", args=[quiz.id]))  # type: ignore[attr-defined]
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Math Quiz")

    def test_take_quiz_requires_login(self):
        quiz = Quiz.objects.create(title="Math Quiz")
        response = self.client.get(reverse("take_quiz", args=[quiz.id]))  # type: ignore[attr-defined]
        self.assertEqual(response.status_code, 302)

    def test_take_quiz_with_login(self):
        user = User.objects.create_user(username="quizuser", password="pass")
        self.client.login(username="quizuser", password="pass")
        quiz = Quiz.objects.create(title="Math Quiz")
        question = Question.objects.create(quiz=quiz, text="What is 2+2?", order=1)
        choice = Choice.objects.create(question=question, text="4", is_correct=True)
        response = self.client.post(
            reverse("take_quiz", args=[quiz.id]),  # type: ignore[attr-defined]
            {f"question_{question.id}": choice.id},  # type: ignore[attr-defined]
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Attempt.objects.filter(user=user, quiz=quiz).exists())

    def test_quiz_result_with_login(self):
        user = User.objects.create_user(username="resultuser", password="pass")
        self.client.login(username="resultuser", password="pass")
        quiz = Quiz.objects.create(title="Math Quiz")
        attempt = Attempt.objects.create(user=user, quiz=quiz, score=5)
        response = self.client.get(
            reverse("quiz_result", args=[quiz.id, attempt.id])  # type: ignore[attr-defined]
        )
        self.assertEqual(response.status_code, 200)

    def test_leaderboard_with_login(self):
        user = User.objects.create_user(username="leaderuser", password="pass")
        self.client.login(username="leaderuser", password="pass")
        quiz = Quiz.objects.create(title="Math Quiz")
        Attempt.objects.create(user=user, quiz=quiz, score=10)
        response = self.client.get(
            reverse("leaderboard", args=[quiz.id])  # type: ignore[attr-defined]
        )
        self.assertEqual(response.status_code, 200)
