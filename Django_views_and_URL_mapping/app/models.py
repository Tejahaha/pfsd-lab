from django.db import models

class Question(models.Model):
    text=models.CharField(max_length=500)
    opt_a=models.CharField(max_length=200)
    opt_b=models.CharField(max_length=200)
    opt_c=models.CharField(max_length=200)
    opt_d=models.CharField(max_length=200)
    answer=models.CharField(max_length=1)  # 'a','b','c','d'
    def __str__(self): return self.text[:60]
