"""
from django.urls import path
from .views import create_post, post_list

urlpatterns = [
    path('', post_list, name='post_list'),
    path('create/', create_post, name='create_post'),
]"""
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
]
"""
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
]"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='create_post'),
    
]