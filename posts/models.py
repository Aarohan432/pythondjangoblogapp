#from django.db import models

# Create your models here.
#from django.db import models
#from django.contrib.auth.models import User
#from django.conf import settings



"""
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,   # ✅ SAME USER SYSTEM
        related_name='liked_posts',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
"""
"""
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
   # author = models.ForeignKey(User, on_delete=models.CASCADE)
   author = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE
)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
"""

"""
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='user_posts'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
"""
"""
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User,on_delete=models.CASCADE,related_name='posts')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
from django.db import models
from django.conf import settings   # ✅ IMPORTANT
"""
"""
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,   # ✅ CORRECT WAY
        on_delete=models.CASCADE,
        related_name='posts'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
"""
#from django.db import models
#from django.conf import settings   # ✅ IMPORTANT
"""
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,   # ✅ CORRECT WAY
        on_delete=models.CASCADE,
        related_name='posts'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    #likes = models.ManyToManyField(settings.AUTH_USER_MODEL,related_name='liked_posts',blank=True)
    likes = models.ManyToManyField(User,related_name='posts_likes', # ✅ DIFFERENT NAME
                                   blank=True)

    def __str__(self):
        return self.title
"""
from django.db import models
from django.conf import settings

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='blog_posts'
    )

    likes = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name='blog_liked_posts',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title