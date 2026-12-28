 monkeymasa
from django.contrib import auth, messages

from datetime import timedelta

from django.contrib import auth
main
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import LoginForm, SignUpForm
from .models import Chat, ChatRoom, Comment, Like, Note, NoteComment, NoteLike, Post, User

SORT_CHOICES = {
    "new": "新しい順",
    "old": "古い順",
    "popular": "いいねが多い順",
    "popular_today": "今日のいいね順",
    "comments": "コメントが多い順",
    "comments_today": "今日のコメントが多い順"
}

NOTE_SORT_CHOICES = {
    "new": "新しい順",
    "popular": "いいねが多い順",
    "random": "ランダム順",
}


def _active_notes_queryset():
    cutoff = timezone.now() - timedelta(hours=24)
    return (
        Note.objects.filter(note_at__gte=cutoff)
        .select_related("note_by")
        .prefetch_related("comments__comment_by")
        .annotate(like_count=Count("likes", distinct=True))
    )


@login_required
def home(request):
    comment_error = None
    comment_error_post_id = None
    if request.method == "POST":
monkeymasa
        delete_comment_id = request.POST.get("delete_comment_id")
        if delete_comment_id:
            Comment.objects.filter(pk=delete_comment_id, comment_by=request.user).delete()
            return redirect ("home")
        post_id=int(request.POST.get("post_id","0"))
        comment_text=request.POST.get("comment_text", "").strip()

        post_id = request.POST.get("post_id", "").strip()
        comment_text = request.POST.get("comment_text", "").strip()
main
        if not comment_text or len(comment_text) > 300:
            messages.error(request, "コメントは300文字以内にしてください")
            return redirect("home")
        else:
            post=get_object_or_404(Post, pk=post_id)
            Comment.objects.create(
                            comment_by=request.user,
                            comment_to=post,
                            text=comment_text,
                            )
            return redirect("home")

        post = get_object_or_404(Post, pk=post_id)
        Comment.objects.create(
            comment_by=request.user,
            comment_to=post,
            text=comment_text,
        )

        return redirect("home")


        return redirect(reverse("home") + f"#post-{post_id}")

    query = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "new")
    if sort not in SORT_CHOICES:
        sort = "new"

    posts = Post.objects.select_related("post_by").annotate(like_count=Count("likes", distinct=True), comment_count=Count("comments", distinct=True))

    if query:
        posts = posts.filter(text__icontains=query)

    if sort == "old":
        posts = posts.order_by("post_at")
    elif sort == "popular":
        posts = posts.order_by("-like_count", "-post_at")
    elif sort == "popular_today":
        today = timezone.localdate()
        posts = posts.filter(post_at__date=today).order_by("-like_count", "-post_at")
    elif sort == "comments":
        posts = posts.order_by("-comment_count", "-post_at")
    elif sort == "comments_today":
        today = timezone.localdate()
        posts = posts.filter(post_at__date=today).order_by("-comment_count", "-post_at")
    else:
        posts = posts.order_by("-post_at")

    liked_post_ids = set(
        Like.objects.filter(like_by=request.user).values_list("like_to_id", flat=True)
    )
    context = {
        "posts": posts,
        "liked_post_ids": liked_post_ids,
        "query": query,
        "sort": sort,
        "sort_label": SORT_CHOICES[sort],
        "comment_error": comment_error,
        "comment_error_post_id": comment_error_post_id,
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
    account_user = get_object_or_404(User, pk=user_id)
    posts = Post.objects.filter(post_by=account_user)
    context = {
        "account_user": account_user,
        "posts": posts,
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


@login_required
@require_POST
def like(request, post_id):
    post = get_object_or_404(Post, pk=post_id)
    likes = Like.objects.filter(like_by=request.user, like_to=post)
    if likes.exists():
        likes.delete()
        is_liked = False
    else:
        Like.objects.create(like_by=request.user, like_to=post)
        is_liked = True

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
    return JsonResponse({"users": results})


@login_required
def notes(request):
    query = request.GET.get("q", "").strip()
    sort = request.GET.get("sort", "new")
    if sort not in NOTE_SORT_CHOICES:
        sort = "new"

    base_qs = _active_notes_queryset()

    ranking_notes = base_qs.order_by("-like_count", "-note_at")[:5]

    feed_qs = base_qs
    if query:
        feed_qs = feed_qs.filter(text__icontains=query)

    if sort == "popular":
        feed_qs = feed_qs.order_by("-like_count", "-note_at")
    elif sort == "random":
        feed_qs = feed_qs.order_by("?")
    else:
        feed_qs = feed_qs.order_by("-note_at")
    

    liked_note_ids = set(
        NoteLike.objects.filter(like_by=request.user).values_list("like_to_id", flat=True)
    )

    context = {
        "notes": feed_qs,
        "ranking_notes": ranking_notes,
        "liked_note_ids": liked_note_ids,
        "query": query,
        "sort": sort,
        "sort_label": NOTE_SORT_CHOICES[sort],
        "sort_choices": NOTE_SORT_CHOICES,
        "error": None,
        "note_text": "",
    }
    return render(request, "main/notes.html", context)


@login_required
@require_POST
def note_create(request):
    text = request.POST.get("text", "").strip()
    error = None

    if len(text) < 5:
        error = "ノートは5文字以上で入力してください"
    elif len(text) > 30:
        error = "ノートは30文字以内で入力してください"

    if error:
        base_qs = _active_notes_queryset()
        liked_note_ids = set(
            NoteLike.objects.filter(like_by=request.user).values_list("like_to_id", flat=True)
        )
        context = {
            "notes": base_qs.order_by("-note_at"),
            "ranking_notes": base_qs.order_by("-like_count", "-note_at")[:5],
            "liked_note_ids": liked_note_ids,
            "query": "",
            "sort": "new",
            "sort_label": NOTE_SORT_CHOICES["new"],
            "sort_choices": NOTE_SORT_CHOICES,
            "error": error,
            "note_text": text,
        }
        return render(request, "main/notes.html", context)

    Note.objects.create(text=text, note_by=request.user)
    return redirect("notes")


@login_required
@require_POST
def note_delete(request, note_id):
    note = get_object_or_404(Note, pk=note_id, note_by=request.user)
    note.delete()
    return redirect("notes")


@login_required
@require_POST
def note_like(request, note_id):
    note = get_object_or_404(Note, pk=note_id)
    likes = NoteLike.objects.filter(like_by=request.user, like_to=note)
    if likes.exists():
        likes.delete()
        is_liked = False
    else:
        NoteLike.objects.create(like_by=request.user, like_to=note)
        is_liked = True

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return JsonResponse(
            {
                "is_liked": is_liked,
                "like_count": note.likes.count(),
            }
        )
    return redirect("notes")


@login_required
@require_POST
def note_comment(request, note_id):
    note = get_object_or_404(Note, pk=note_id)
    comment_text = request.POST.get("comment_text", "").strip()
    if comment_text and len(comment_text) <= 200:
        NoteComment.objects.create(
            comment_by=request.user,
            comment_to=note,
            text=comment_text,
        )
    return redirect(request.META.get("HTTP_REFERER") or "notes")


class LoginView(auth_views.LoginView):
    authentication_form = LoginForm
    template_name = "main/login.html"


def signup(request):
    if request.method == "GET":
        form = SignUpForm()
    elif request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            if user:
                auth.login(request, user)
            return redirect("home")
    context = {"form": form}
    return render(request, "main/signup.html", context)


def login(request):
    return render(request, "main/login.html")