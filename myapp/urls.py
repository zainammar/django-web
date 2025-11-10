from django.contrib import admin
from django.urls import path
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')  # 👈 load home.html template

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),  # 👈 main page route
]
