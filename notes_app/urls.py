""""URL configuration for the notes_app."""
from django.urls import path
from . import views

urlpatterns = [
    #Home page showing list of topics
    path('', views.topic_list, name='topic_list'),
    #Page showing list of notes
    path('notes/', views.note_list, name='note_list'),
]