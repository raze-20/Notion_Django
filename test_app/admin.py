from django.contrib import admin

from .models import Comment

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('content', 'created_at')
    search_fields = ('content',)
    ordering = ('-created_at',)
