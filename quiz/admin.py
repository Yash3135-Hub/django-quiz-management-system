from django.contrib import admin
from .models import Quiz, Question, QuizResult

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1

@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'total_questions', 'created_at')
    search_fields = ('title',)
    inlines = [QuestionInline]

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_text', 'quiz', 'correct_answer')
    list_filter = ('quiz', 'correct_answer')
    search_fields = ('question_text',)

@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'total_questions', 'submitted_at')
    list_filter = ('quiz', 'submitted_at')
    search_fields = ('user__username', 'quiz__title')