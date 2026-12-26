from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Chat, ChatRoom, Post, User

@login_required
def home(request):
    posts = Post.objects.all()
    context = {
        "posts" : posts
    }
    return render(request, "main/home.html", context)
@login_required
def post(request):
    return render(request, "main/post.html")
@login_required
def account(request, user_id):
    account_user=get_object_or_404(User, pk=id)
    posts=Post.objects.filter(post_by=account_user)
    context={
        "account_user":account_user,
        "posts":posts,
    }
    return render(request, "main/account.html")
@login_required
def chat_list(request):
    users = User.objects.exclude(pk=request.user.pk).order_by("username")
    context = {
        "users": users,
    }
    return render(request, "main/chat_list.html", context)
@login_required
def chat_room(request, user_id):
    return render(request, "main/chat_room.html")