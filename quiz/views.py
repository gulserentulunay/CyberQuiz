from django.shortcuts import render , redirect
from . import models
from django.urls import reverse , reverse_lazy
import json
import os
from django.conf import settings
from django.shortcuts import render
from django.contrib.auth import login
from django.views.generic.edit import CreateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from .models import UserScore


# Create your views here.


def question_view():
    file_path = os.path.join(settings.BASE_DIR, "quiz", "question.json")
    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


def quiz_view(request):
    questions = question_view()
    score = None

    if request.method == "POST":
        score = 0
        for i,q in enumerate(questions , start=1):
            user_answer = request.POST.get(f"q{i}")
            if user_answer == q["answer"]:
                score +=10


        if request.user.is_authenticated:
            user_score, created = UserScore.objects.get_or_create(user=request.user)
            if score > user_score.highest_score:
                user_score.highest_score = score
                user_score.save()
        
       
        return render(request , "quiz/score.html", {"score":score})
    return render(request, "quiz/question.html", {"questions": questions})


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect("quiz")  
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})

def user_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user) 
            return redirect("quiz")
    else:
        form = AuthenticationForm()
    return render(request, "registration/login.html", {"form": form})





def leaderboard(request):
    scores = UserScore.objects.all().order_by("-highest_score")
    return render(request , "leaderboard.html" , {"scores":scores})



