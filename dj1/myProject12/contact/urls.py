from django.urls import path
from . import views
urlpatterns = [
    path('', views.contactForm, name = 'contactForm'),
    path('/submit', views.submitContact, name = 'submitContact'),

]