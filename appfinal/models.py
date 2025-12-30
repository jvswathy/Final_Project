from django.db import models
from django.contrib.auth.models import User

class category(models.Model):
    category_name=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    Updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.category_name
Status_choices=[
    ('draft','Draft'),
    ('published','Published')
]
class Articles(models.Model):
    title=models.CharField(max_length=1000)
    slug=models.SlugField(max_length=1000)
    Short_desc=models.TextField(max_length=10000)
    Long_desc=models.TextField(max_length=100000)
    author=models.ForeignKey(to=User,on_delete=models.CASCADE)
    Category=models.ForeignKey(to=category,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    Updated_at=models.DateTimeField(auto_now=True)
    image=models.ImageField(upload_to='project_final/media')
    Status=models.CharField(choices=Status_choices)
    is_trending=models.BooleanField(default=False)