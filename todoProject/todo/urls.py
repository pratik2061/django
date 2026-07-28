from django.urls import path
from . import views
urlpatterns = [
 path('',views.home, name="todo_home"),  
 path('details/<int:task_id>/',views.details, name="todo_details")
]