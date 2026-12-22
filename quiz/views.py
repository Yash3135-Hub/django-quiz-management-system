from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Quiz, Question, QuizResult
from .forms import ProfileUpdateForm, QuizForm, QuestionForm

staff_required = user_passes_test(lambda u: u.is_active and u.is_staff)


def home_view(request):
    quizzes = Quiz.objects.all().order_by('-created_at')
    total_questions_count = Question.objects.count()
    return render(request, 'home.html', {
        'quizzes': quizzes,
        'total_questions_count': total_questions_count,
    })


def quiz_list_view(request):
    quizzes = Quiz.objects.all().order_by('-created_at')
    return render(request, 'quiz_list.html', {'quizzes': quizzes})


@login_required
def quiz_detail_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    questions = quiz.questions.all()

    if request.method == 'POST':
        score = 0
        total_questions = questions.count()

        for q in questions:
            selected_answer = request.POST.get(f'question_{q.id}')
            if selected_answer == q.correct_answer:
                score += 1

        QuizResult.objects.create(
            user=request.user,
            quiz=quiz,
            score=score,
            total_questions=total_questions,
        )

        return render(request, 'quiz_result.html', {
            'quiz': quiz,
            'score': score,
            'total_questions': total_questions,
        })

    return render(request, 'quiz_detail.html', {
        'quiz': quiz,
        'questions': questions,
    })


@login_required
def my_results_view(request):
    results = QuizResult.objects.filter(user=request.user).select_related('quiz')
    return render(request, 'my_results.html', {'results': results})


@login_required
def profile_view(request):
    full_name = request.user.get_full_name() or 'Not set'
    return render(request, 'profile.html', {
        'full_name': full_name,
    })


@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully.')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=request.user)

    return render(request, 'edit_profile.html', {
        'form': form,
    })


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})


# --- Custom Admin Panel Views ---

@login_required
@staff_required
def admin_dashboard_view(request):
    quizzes = Quiz.objects.prefetch_related('questions').order_by('-created_at')
    return render(request, 'panel/dashboard.html', {
        'quizzes': quizzes,
        'quiz_count': Quiz.objects.count(),
        'question_count': Question.objects.count(),
        'result_count': QuizResult.objects.count(),
    })


@login_required
@staff_required
def quiz_create_view(request):
    form = QuizForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Quiz created successfully.')
        return redirect('admin_dashboard')
    return render(request, 'panel/quiz_form.html', {'form': form, 'mode': 'Create'})


@login_required
@staff_required
def quiz_edit_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    form = QuizForm(request.POST or None, instance=quiz)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Quiz updated successfully.')
        return redirect('admin_dashboard')
    return render(request, 'panel/quiz_form.html', {'form': form, 'mode': 'Edit'})


@login_required
@staff_required
def quiz_delete_view(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id)
    if request.method == 'POST':
        quiz.delete()
        messages.success(request, 'Quiz deleted successfully.')
    return redirect('admin_dashboard')


@login_required
@staff_required
def question_create_view(request):
    form = QuestionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Question added successfully.')
        return redirect('admin_dashboard')
    return render(request, 'panel/question_form.html', {'form': form, 'mode': 'Add'})


@login_required
@staff_required
def question_edit_view(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    form = QuestionForm(request.POST or None, instance=question)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Question updated successfully.')
        return redirect('admin_dashboard')
    return render(request, 'panel/question_form.html', {'form': form, 'mode': 'Edit'})


@login_required
@staff_required
def question_delete_view(request, question_id):
    question = get_object_or_404(Question, id=question_id)
    if request.method == 'POST':
        question.delete()
        messages.success(request, 'Question deleted successfully.')
    return redirect('admin_dashboard')


@login_required
@staff_required
def admin_results_view(request):
    results = QuizResult.objects.select_related('user', 'quiz')
    return render(request, 'panel/results.html', {'results': results})
