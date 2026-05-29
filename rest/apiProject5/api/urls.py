from django.urls import path
from. import views

urlpatterns = [
    path('', views.student_list, name = 'student_list'),
    path('add/', views.add_student, name='add_student'),
    path('update/<int:pk>/', views.update_student, name='update_student'),
]