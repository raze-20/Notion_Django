from django.shortcuts import render

from .models import Topic, Note

def topic_list(request):
    # Logic to retrieve and display a list of topics
    topics = Topic.objects.order_by('date_added')
    context = {'topics': topics}
    return render(request, 'notes_app/topic_list.html', context)

def note_list(request):
    # Logic to retrieve and display a list of notes
    notes = Note.objects.order_by('created_at')
    context = {'notes': notes}
    return render(request, 'notes_app/note_list.html', context)