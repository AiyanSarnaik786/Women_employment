from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from .models import WomanUser

def home(request):
    return render(request, "home.html")

def register(request):
    if request.method == "POST":
        WomanUser.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            qualification=request.POST['qualification'],
            skills=request.POST['skills'],
            location=request.POST['location'],
            email=request.POST['email'],
            password=request.POST['password']
        )
        return redirect('login')
    return render(request, "register.html")

def login_user(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        user = WomanUser.objects.filter(email=email, password=password).first()

        if user:
            request.session['user'] = user.email
            return redirect('jobs')
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")

def jobs(request):
    jobs_list = [
        {"title": "Data Entry Executive", "qualification": "10+2", "location": "Mumbai"},
        {"title": "Python Intern", "qualification": "Degree", "location": "Remote"},
        {"title": "Office Assistant", "qualification": "Diploma", "location": "Pune"},
    ]
    return render(request, "jobs.html", {"jobs": jobs_list})



