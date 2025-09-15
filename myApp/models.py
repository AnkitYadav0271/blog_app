from django.db import models
from ckeditor.fields import RichTextField

# Create your models here.
class Post(models.Model):
    sno = models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    content = models.CharField()
    slug = models.SlugField(max_length=250)
    
    author = models.CharField(max_length=20)
    timestamp = models.DateTimeField(blank=True)
    image = models.ImageField(upload_to="post_images",blank=True,null=True)


def __str__(self):
    return self.title    