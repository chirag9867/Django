from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Contact

# Create your views here.

def contactForm(request):
    return render(request, 'contact.html')

def submitContact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')

        if name and message:
            Contact.objects.create(name = name, message = message)
            return HttpResponse(f"Thank you, {name} for your contact")
        else:
            return HttpResponse(f"Please provide with contact details")
        
    return redirect('contactForm')
