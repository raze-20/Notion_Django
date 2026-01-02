from django.db import models
    
class Topic(models.Model):
    """
    A topic the user is learning about.
    """
    name = models.CharField(max_length=200, default='New Topic')
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """
        Docstring for __str__
        
        :param self: Description
        """
        return self.name
    
class Note(models.Model):
    """
    A note the user has taken.
    """
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title