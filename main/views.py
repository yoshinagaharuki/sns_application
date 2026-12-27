from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from django.urls import reverse
from .models import Chat, ChatRoom, Post, User, Like

@login_required
def home(request):
    posts = Post.objects.all()
    liked_post_ids = Like.objects.filter(like_by=request.user).values_list(
        "like_to_id", flat=True #いいねしている投稿の id の一覧を作る部分を追加
    )
    context = {
        "posts" : posts,
        "liked_post_ids" : liked_post_ids,
    }
    return render(request, "main/home.html", context)
@login_required
def post_form(request):
    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()
        image = request.FILES.get("image")

        if not image:
            error = "投稿には画像が必要です"
        elif not text:
            error = "投稿文を入力してください"
        elif len(text) > 200:
            error = "投稿文は200文字以内で入力してください"
        else:
            Post.objects.create(
                text=text,
                image=image,
                post_by=request.user,
            )
            return redirect("home")

    context = {
        "text": text,
        "error": error,
    }
    return render(request, "main/post_form.html", context)
@login_required
def account(request, user_id):
    account_user=get_object_or_404(User, pk=user_id)
    posts=Post.objects.filter(post_by=account_user)
    context={
        "account_user":account_user,
        "posts":posts,
    }
    return render(request, "main/account.html", context)
@login_required
def chat_list(request):
    keyword = request.GET.get("q", "").strip()  
    users = User.objects.exclude(pk=request.user.pk).order_by("username")
    if keyword:
        users = users.filter(username__icontains=keyword)
    context = {
        "users": users,
        "keyword": keyword, 
    }
    return render(request, "main/chat_list.html", context)
    
@login_required
def chat_room(request, user_id):
    chat_partner = get_object_or_404(User, pk=user_id)

    if chat_partner == request.user:
        return redirect("chat_list")

    user1_id, user2_id = sorted([request.user.pk, chat_partner.pk])
    room, created = ChatRoom.objects.get_or_create(
        user1_id=user1_id,
        user2_id=user2_id,
    )

    text = ""
    error = None

    if request.method == "POST":
        text = request.POST.get("text", "").strip()

        if not text:
            error = "チャットを入力してください"
        elif len(text) > 500:
            error = "チャットが長すぎます"
        else:
            Chat.objects.create(
                content=text,
                room=room,
                sent_by=request.user,
            )
            return redirect("chat_room", user_id=chat_partner.pk)

    chats = room.chats.all()

    context = {
        "chat_partner": chat_partner,
        "chats": chats,
        "text": text,
        "error": error,
    }
    return render(request, "main/chat_room.html", context)

@login_required
def post_delete(request, post_id):
    post = get_object_or_404(Post, pk=post_id, post_by=request.user)

    if request.method == "POST":
        post.delete()
        return redirect("account", user_id=request.user.pk)

    context = {
        "post": post,
    }
    return render(request, "main/post_delete_confirm.html", context)

@login_required #POST 以外の方法でアクセスされたときに「405 Method Not Allowed」のエラーを返す
@require_POST
def like(request, post_id):
    post = get_object_or_404(Post, pk=post_id) #
    likes = Like.objects.filter(like_by=request.user) #ログインしているユーザーが、この投稿にしたいいねを取得
    if likes.exists():
        likes.delete()
        is_liked=False
    else:
        Like.objects.create(like_by=request.user, like_to=post)
        is_liked = True
    #JSのデータ型を返す
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_liked": is_liked,
                "like_count": post.likes.count(),
            }
        )
    return redirect("home") 

@login_required
def user_search(request):
    keyword = request.GET.get("q", "").strip()  
    users = User.objects.exclude(pk=request.user.pk).order_by("username")
    if keyword:
        users = users.filter(username__icontains=keyword)

    results = []

    for user in users:
        results.append(
            {
                "username": user.username,
                "url": reverse("chat_room", args=[user.pk]),
            }
        )
    return JsonResponse({"users" :results})
    context = {
        "users": users,
        "keyword": keyword, 
    }
    return render(request, "main/chat_list.html", context)