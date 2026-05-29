from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.studentCreate, name='studentCreate'),
    #path('', views.studentList, name='studentList')
    
]
