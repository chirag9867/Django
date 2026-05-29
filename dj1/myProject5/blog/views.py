from django.shortcuts import render
from datetime import datetime
# Create your views here.
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

def home(request):
    context = {
        "name" : "Chirag Mahajan",
        "age" : 26,
        "skill" : ['python', 'django'],
        "user" : User('Kumar', 31),
        "blog" :{
            "title": "Django Template Intro",
            "author": {
                "name": "Manvi"
            },
            "content": "<b>This is bold</b>",
            "created_at": datetime(2026,5,14,10,30)
        },
        "empty_value": None
    }
    return render(request, 'blog/home.html', context)