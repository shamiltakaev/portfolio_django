from django.db import models

# Create your models here.
class Blog(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_posted = models.DateField(auto_now_add=True)
    
    def __str__(self) -> str:
        return f"{self.title}"