from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Student
from .serializer import StudentSerializer

# Create your views here.
#CRUD operations in API_View
class StudentAPI(APIView):
    #Read all or single data
    def get(self, request, pk=None):
        if pk:
            try:
                student = Student.objects.get(id = pk)
                serializer = StudentSerializer(student)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Student.DoesNotExist:
                return Response({'error': f"No Student found with id: {pk}"}, status=status.HTTP_404_NOT_FOUND)
        else:
            student = Student.objects.all()
            serializer = StudentSerializer(student, many = True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        
    #Create data
    def post(self, request):
        serializer = StudentSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_404_NOT_FOUND)
        
    #Update Data
    def put(self, request, pk):
        try:
            student = Student.objects.get(id = pk)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student, data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        try:
            student = Student.objects.get(id = pk)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)
        
        serializer = StudentSerializer(student, data = request.data, partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        return Response(status=status.HTTP_400_BAD_REQUEST)
    
    #delete Data
    def delete(self, request, pk):
        try:
            student = Student.object.get(id = pk)
        except Student.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        # serializer = StudentSerializer(student, data = request.data)
        # if 
        student.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)