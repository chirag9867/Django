from django.shortcuts import render
from rest_framework import generics, mixins
from .models import Student
from .serializer import StudentSerializer
# Create your views here.


class StudentListCreateAPI(
    generics.GenericAPIView,
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    #Read all data
    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)
    
    #Create Data
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    

class StudentRetrieveUpdateDelete(
    generics.GenericAPIView,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin
):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

    #GET single data
    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)
    
    #UPDATE data
    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)
    
    #DELETE Data
    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)



