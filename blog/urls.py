"""
from django.urls import path
from . import views
#from django.contrib.auth import views as auth_views


from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('blog.urls')),     # 🔐 auth + home
    path('posts/', include('posts.urls'))  # 📝 posts
]"""
#from django.urls import path
#from . import views
#from django.contrib.auth import views as auth_views
#app_name = 'blog'
"""
urlpatterns = [
    path('', views.home, name='home'),
    

    path('register/', views.register, name='register'),
    path('myblogs/', views.my_blogs, name='my_blogs'),
    path('vlog/edit/<int:id>/', views.edit_vlog, name='edit_vlog'),
    path('vlog/delete/<int:id>/', views.delete_vlog, name='delete_vlog'),
    path('like/<int:post_id>/', views.like_post, name='like_post'),



#path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),
   # path('myblogs/', views.my_blogs, name='my_blogs'),

    #path('myblogs/', views.my_blogs, name='my_blogs'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
"""
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

app_name = 'blog'   # 🔥 YE LINE MUST HAI

urlpatterns = [
    
    path('', views.home, name='home'),
    # REGISTER
    path('register/', views.register, name='register'),

    path('register/', views.register, name='register'),
    path('myblogs/', views.my_blogs, name='my_blogs'),
    #path('myblogs/', views.my_blogs, name='my_blogs')

    path('vlog/edit/<int:id>/', views.edit_vlog, name='edit_vlog'),
    path('vlog/delete/<int:id>/', views.delete_vlog, name='delete_vlog'),
    
    path('like/<int:post_id>/', views.like_post, name='like_post'),
    path('comment/<int:post_id>/', views.add_comment, name='add_comment'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
"""
urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
]"""
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('blog.urls')),        # 🔐 auth
    path('posts/', include('posts.urls')), # 📝 posts
]
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
"""
"""
urlpatterns = [
    path('', views.home, name='home'),

    path('register/', views.register, name='register'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),

    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]
               

"""
















