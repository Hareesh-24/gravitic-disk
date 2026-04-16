from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('setup/', views.setup_profile, name='setup_profile'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('log/', views.log_decision, name='log_decision'),
    path('history/', views.log_history, name='log_history'),
    path('log/<int:log_id>/edit/', views.edit_log, name='edit_log'),
    path('log/<int:log_id>/delete/', views.delete_log, name='delete_log'),
    path('register/', views.register, name='register'),
]
