from django.shortcuts import render,redirect
from .models import Member

# Create your views here.
def home(request):
    return render(request, 'home.html')

def register(request):
     if request.method == 'POST':
          name = request.POST.get('name', '')
          phone = request.POST.get('phone','')
          email = request.POST.get('email', '')
          district = request.POST.get('district', '')
          location = request.POST.get('location', '')

          Member.objects.create(
               name=name,
               phone=phone,
               email=email,
               district=district,
               location=location
          )
          return render(request, 'success.html')
          

     return render(request, 'register.html')
