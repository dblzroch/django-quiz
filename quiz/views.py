"""Quiz views."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Answer, Attempt, Choice, Quiz


def quiz_list(request):
    """List all active quizzes."""
    quizzes = Quiz.objects.filter(is_active=True)
    return render(request, "quiz/quiz_list.html", {"quizzes": quizzes})


def quiz_detail(request, quiz_id):
    """Show a quiz and its questions."""
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    questions = quiz.questions.all()
    return render(
        request,
        "quiz/quiz_detail.html",
        {"quiz": quiz, "questions": questions},
    )


@login_required
def take_quiz(request, quiz_id):
    """Take a quiz and submit answers."""
    quiz = get_object_or_404(Quiz, id=quiz_id, is_active=True)
    if request.method == "POST":
        score = 0
        attempt = Attempt.objects.create(user=request.user, quiz=quiz)
        for question in quiz.questions.all():
            choice_id = request.POST.get(f"question_{question.id}")
            if choice_id:
                choice = Choice.objects.get(id=choice_id)
                Answer.objects.create(attempt=attempt, question=question, choice=choice)
                if choice.is_correct:
                    score += 1
        attempt.score = score
        attempt.save()
        return redirect("quiz_result", quiz_id=quiz.id, attempt_id=attempt.id)
    return render(
        request,
        "quiz/take_quiz.html",
        {"quiz": quiz, "questions": quiz.questions.all()},
    )


@login_required
def quiz_result(request, quiz_id, attempt_id):
    """Show quiz result."""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempt = get_object_or_404(Attempt, id=attempt_id, quiz=quiz, user=request.user)
    return render(request, "quiz/result.html", {"quiz": quiz, "attempt": attempt})


@login_required
def leaderboard(request, quiz_id):
    """Show leaderboard for a quiz."""
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempts = Attempt.objects.filter(quiz=quiz).order_by("-score")[:10]
    return render(
        request, "quiz/leaderboard.html", {"quiz": quiz, "attempts": attempts}
    )
