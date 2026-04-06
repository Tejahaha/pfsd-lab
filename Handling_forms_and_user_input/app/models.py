from django.db import models

class Feedback(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    subject=models.CharField(max_length=200)
    message=models.TextField()
    rating=models.IntegerField(choices=[(i,i) for i in range(1,6)])
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.name} - {self.subject}"
