"""
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model

from .forms import RegisterForm
from posts.models import Post

User = get_user_model()


# ---------------- LOGIN PAGE ----------------
def login_view(request):
    return render(request, 'registration/login.html')


# ---------------- REGISTER PAGE ----------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            # ✅ UserCreationForm already checks:
            # - username unique
            # - password match
            # - password strength
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully ✅")
            return redirect('home')

        # ❌ form invalid
        messages.error(request, "Please fix the errors below ❌")

    else:
        form = RegisterForm()

    return render(request, 'blog/register.html', {'form': form})


# ---------------- HOME PAGE ----------------
@login_required
def home(request):
    # 👉 Create post
    if request.method == "POST":
        Post.objects.create(
            title=request.POST.get('title'),
            content=request.POST.get('content'),
            author=request.user
        )
        return redirect('home')

    # 👉 List posts
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/home.html', {'posts': posts})
def my_blogs(request):
    posts = Post.objects.filter(author=request.user)
    return render(request, 'blog/my_blogs.html', {'posts': posts})
@login_required
def delete_vlog(request, id):
    vlog = get_object_or_404(Vlog, id=id, user=request.user)

    if request.method == "POST":
        vlog.delete()
        return redirect('home')

    return render(request, 'blog/delete_confirm.html', {'vlog': vlog})
"""
"""

@login_required
def edit_vlog(request, id):
    vlog = get_object_or_404(Vlog, id=id, user=request.user)
    if request.method == "POST":
        vlog.title = request.POST['title']
        vlog.content = request.POST['content']
        vlog.save()
        return redirect('home')
    return render(request, 'blog/edit_vlog.html', {'vlog': vlog})
"""
"""
@login_required
def edit_vlog(request, id):
    vlog = get_object_or_404(Post, id=id, author=request.user)
    if request.method == "POST":
        vlog.title = request.POST.get('title')
        vlog.content = request.POST.get('content')
        vlog.save()
        return redirect('home')
    return render(request, 'blog/edit_vlog.html', {'vlog': vlog})
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model

#from django.shortcuts import render, get_object_or_404, redirect
#from django.contrib.auth.decorators import login_required
from .models import Post, Comment


from .forms import RegisterForm


User = get_user_model()


# ---------------- LOGIN PAGE ----------------
def login_view(request):
    return render(request, 'registration/login.html')


# ---------------- REGISTER PAGE ----------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully ✅")
            return redirect('blog:home')  # ✅ use app namespace
        else:
            messages.error(request, "Please fix the errors below ❌")

    else:
        form = RegisterForm()

    return render(request, 'blog/register.html', {'form': form})


# ---------------- HOME PAGE (CREATE + LIST POSTS) ----------------
@login_required
def home(request):
    # CREATE POST
    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')

        if title and content:
            Post.objects.create(
                title=title,
                content=content,
                author=request.user
            )
            messages.success(request, "Post created successfully ✅")
            return redirect('blog:home') 
        else:
            messages.error(request, "Title & content required ❌")

    # LIST POSTS
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'blog/home.html', {'posts': posts})


# ---------------- EDIT POST ----------------
@login_required
def edit_vlog(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)

    if request.method == "POST":
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        post.save()
        messages.success(request, "Post updated successfully ✏️")
        return redirect('home')

    return render(request, 'blog/edit_vlog.html', {'vlog': post})


# ---------------- DELETE POST ----------------
@login_required
def delete_vlog(request, id):
    post = get_object_or_404(Post, id=id, author=request.user)

    if request.method == "POST":
        post.delete()
        messages.success(request, "Post deleted successfully 🗑")
        return redirect('home')

    return render(request, 'blog/delete_confirm.html', {'vlog': post})


# ---------------- MY BLOGS ----------------
@login_required
def my_blogs(request):
    posts = Post.objects.filter(author=request.user).order_by('-created_at')
    return render(request, 'blog/my_blogs.html', {'posts': posts})
@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.user in post.likes.all():
        post.likes.remove(request.user) # 👎 unlike
    else:
        post.likes.add(request.user) # 👍 like
    return redirect('blog_home')
"""
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        text = request.POST.get("comment")
        if text:
            Post.objects.create(
                post=post,
                user=request.user,
                text=text
            )
    return redirect('blog_home')
"""


@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.user in post.likes.all():
        post.likes.remove(request.user)   # 👎 dislike
    else:
        post.likes.add(request.user)      # 👍 like

    return redirect('blog:blog_home')

"""
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        text = request.POST.get("comment")
        if text:
            Comment.objects.create(post=post, # ✅ Post OBJECTauthor=request.user, # ✅ model field
            content=text # ✅ model field
             )

    return redirect('blog:blog_home')
"""
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    if request.method == "POST":
        text = request.POST.get("comment")
        if text:
            Comment.objects.create(post=post,author=request.user,content=text)


     

    return redirect('blog:home')
    #return redirect('blog:post_detail', post_id=post.id)