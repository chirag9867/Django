from django.shortcuts import render
from .models import Student
from .serializer import StudentSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

# Create your views here.
@api_view(['GET'])
def student_list(request):
    student = Student.objects.all()
    serializer = StudentSerializer(student, many = True)
    return Response(serializer.data, status=status.HTTP_200_OK)