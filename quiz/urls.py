from django.contrib import admin
from . import views
from django.urls import path





urlpatterns = [
    path("questions/" ,views.quiz_view , name="quiz"),
    path('signup/', views.signup, name="signup"),
    path('login/' ,views.user_login, name="login" ),
    path('leaderboard/' , views.leaderboard , name="leaderboard"),
    
      
]