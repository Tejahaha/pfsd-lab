from django.db import models

class Survey(models.Model):
    name=models.CharField(max_length=100)
    teaching=models.IntegerField()    # 1-5
    content=models.IntegerField()
    facilities=models.IntegerField()
    overall=models.IntegerField()
    comment=models.TextField(blank=True)
    submitted_at=models.DateTimeField(auto_now_add=True)
