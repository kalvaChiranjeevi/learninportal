from django.urls import path
from . import views

app_name = 'academy'

urlpatterns = [
    path('trainer/', views.trainer, name='trainer'),
    path('course/', views.course, name='course'),
    path('students/', views.student, name='student'),
    path('', views.home, name='home'),
]