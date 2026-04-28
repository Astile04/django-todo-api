from django.urls import path
from . import api_views

urlpatterns = [
    path('todos/', api_views.todo_list),
    path('todos/<int:pk>/', api_views.todo_detail),
]