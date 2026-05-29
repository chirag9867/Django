from django.shortcuts import render
from datetime import datetime
# Create your views here.

def blog_detail(request):
    post = {
        'title': '<b>my Second Template Post</b>',
        'description': 'Django is a high level programming language',
        'author': None,
        'created_at': datetime(2026,5,14,7,9),
        'commentCount': 5,
        'tags': ['python', 'django', 'GenAI', 'RAG']

    }
    return render(request, 'blog/blog_details.html', {'post': post})
