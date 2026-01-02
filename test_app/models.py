from django.db import models

class Comment(models.Model):
    """
    A model representing a user comment.
    """
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.content[:20]  # Return first 20 characters of the comment   