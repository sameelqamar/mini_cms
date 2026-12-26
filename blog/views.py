from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import PostForm, RegisterForm
from .models import Post


def home(request):
    posts = Post.objects.filter(status=Post.PUBLISHED)
    return render(request, "post_list.html", {"posts": posts})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()  # the password is hashed here
            login(request, user)  # log the new user in right away
            return redirect("home")
    else:
        form = RegisterForm()  # empty form for a GET request
    return render(request, "registration/register.html", {"form": form})



@login_required
@permission_required("blog.add_post", raise_exception=True) # 403 if the user may not
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)  # build the object, do not save yet
            post.author = request.user  # set the author ourselves
            post.save()
            return redirect("my_posts")  # redirect after POST, so a refresh does not resubmit
    else:
        form = PostForm()
    return render(request, "form.html", {"form": form})

@login_required
@permission_required("blog.publish_post", raise_exception=True)
def review_queue(request):
    posts = Post.objects.filter(status=Post.REVIEW)
    return render(request, "review.html", {"posts": posts})


@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user)  # only my own posts
    return render(request, "post_list.html", {"posts": posts, "heading": "My Posts",
    "show_submit": True})


@login_required
@require_POST
def submit_post(request, post_id):
 # only MY post, and only if it is still a draft
 post = get_object_or_404(Post, id=post_id, author=request.user, status=Post.DRAFT)
 post.status = Post.REVIEW
 post.save()
 return redirect("my_posts")

@login_required
@permission_required("blog.publish_post", raise_exception=True)
@require_POST
def review_post(request, post_id, action):
 post = get_object_or_404(Post, id=post_id, status=Post.REVIEW)
 if action == "publish":
  post.status = Post.PUBLISHED
 elif action == "reject":
  post.status = Post.DRAFT
 post.save()
 return redirect("review_queue")