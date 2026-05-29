from django.urls import path
from . import views

app_name = 'todo'

urlpatterns = [
    path('', views.taskList, name = 'taskList'),
    path('add/', views.taskCreate, name = 'taskCreate'),
    path('edit/<int:pk>/', views.taskUpdate, name = 'taskUpdate'),
    path('delete/<int:pk>/', views.taskDelete, name = 'taskDelete'),
    path('toggle/<int:pk>', views.taskToggle, name = 'taskToggle')
]
