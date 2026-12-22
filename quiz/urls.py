from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('quizzes/', views.quiz_list_view, name='quiz_list'),
    path('quizzes/<int:quiz_id>/', views.quiz_detail_view, name='quiz_detail'),
    path('my-results/', views.my_results_view, name='my_results'),
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Custom Admin Panel routes
    path('panel/', views.admin_dashboard_view, name='admin_dashboard'),
    path('panel/quizzes/new/', views.quiz_create_view, name='quiz_create'),
    path('panel/quizzes/<int:quiz_id>/edit/', views.quiz_edit_view, name='quiz_edit'),
    path('panel/quizzes/<int:quiz_id>/delete/', views.quiz_delete_view, name='quiz_delete'),
    path('panel/questions/new/', views.question_create_view, name='question_create'),
    path('panel/questions/<int:question_id>/edit/', views.question_edit_view, name='question_edit'),
    path('panel/questions/<int:question_id>/delete/', views.question_delete_view, name='question_delete'),
    path('panel/results/', views.admin_results_view, name='admin_results'),
]
