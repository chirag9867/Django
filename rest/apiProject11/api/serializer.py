from rest_framework import serializers
from .models import Author, Books


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Books
        fields = ['id', 'title', 'author']



class AuthorSerializer(serializers.ModelSerializer):
    books = BookSerializer(many = True, read_only = True)
    class Meta:
        model = Author
        fields = ['id', 'name', 'books']