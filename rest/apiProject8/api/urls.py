from django.urls import path
from .views import StudentListCreateAPI, StudentRetrieveUpdateDelete

urlpatterns = [
    path('students/', StudentListCreateAPI.as_view()),
    path('students/<int:pk>/', StudentRetrieveUpdateDelete.as_view())

]