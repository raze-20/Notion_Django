from django.contrib import admin

from .models import Topic, Note


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ('name', 'date_added')
    search_fields = ('name',)
    ordering = ('-date_added',)

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'updated_at')
    search_fields = ('title', 'content')
    ordering = ('-created_at',)