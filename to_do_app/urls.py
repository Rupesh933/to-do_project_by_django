from django.urls import path
from . import views

urlpatterns = [
    path('addTask/', views.addTask, name='addTask'),
    path('mark_done/<int:pk>/', views.mark_done, name='mark_done'),
    path('edit_task/<int:pk>/', views.edit_task, name='edit_task'),
    path('delete_task/<int:pk>/', views.delete_task, name='delete_task'),

    path('mark_undone/<int:pk>/', views.mark_undone, name='mark_undone'),
]
