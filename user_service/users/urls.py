from django.urls import path
from .views import CreateUser, GetUser

urlpatterns = [
    path('users', CreateUser.as_view()),
    path('users/<int:user_id>', GetUser.as_view()),
]
