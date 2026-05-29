from django.shortcuts import render
from rest_framework.decorators import api_view
from .models import Author, Books
from .serializer import AuthorSerializer, BookSerializer
from rest_framework.response import Response

# Create your views here.
@api_view(['GET'])
def normal(request):
    books = Books.objects.all()
    serializer = BookSerializer(books, many = True)
    return Response(serializer.data)

@api_view()