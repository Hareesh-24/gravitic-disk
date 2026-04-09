from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('setup/', views.setup_profile, name='setup_profile'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('log/', views.log_decision, name='log_decision'),
    path('register/', views.register, name='register'),
]
