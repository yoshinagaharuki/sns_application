from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    icon = models.ImageField(null=True, blank=True)


class Post(models.Model):
    text = models.TextField(
        verbose_name="本文",
        max_length=200,
    )
    image = models.ImageField(
        verbose_name="投稿画面",
        upload_to="posts",
    )
    post_at = models.DateTimeField(
        auto_now_add=True,
    )
    post_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="posts",
    )

    class Meta:
        ordering = ["-post_at"]


class ChatRoom(models.Model):
    user1 = models.ForeignKey(
        User,
        verbose_name="ユーザー1",
        on_delete=models.CASCADE,
        related_name="user1",
    )
    user2 = models.ForeignKey(
        User,
        verbose_name="ユーザー2",
        on_delete=models.CASCADE,
        related_name="user2",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user1", "user2"],
                name="unique_chat_room",
            ),
            models.CheckConstraint(
                check=models.Q(user1__lt=models.F("user2")),
                name="unique_chat_room_users",
            ),
        ]


class Chat(models.Model):
    content = models.TextField(
        verbose_name="メッセージ",
        max_length=500,
    )
    chat_at = models.DateTimeField(
        auto_now_add=True,
    )
    room = models.ForeignKey(
        ChatRoom,
        on_delete=models.CASCADE,
        related_name="chats",
    )
    sent_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )


class Like(models.Model):
    like_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    like_to = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="likes",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["like_by", "like_to"],
                name="unique_like",
            ),
        ]


class Comment(models.Model):
    comment_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
    )
    comment_to = models.ForeignKey(
        Post,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    text = models.TextField(max_length=300)
    comment_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["comment_at"]


class Note(models.Model):
    text = models.CharField(
        verbose_name="ノート本文",
        max_length=30,
    )
    note_at = models.DateTimeField(
        auto_now_add=True,
    )
    note_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notes",
    )

    class Meta:
        ordering = ["-note_at"]


class NoteLike(models.Model):
    like_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="note_likes",
    )
    like_to = models.ForeignKey(
        Note,
        on_delete=models.CASCADE,
        related_name="likes",
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["like_by", "like_to"],
                name="unique_note_like",
            ),
        ]


class NoteComment(models.Model):
    comment_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="note_comments",
    )
    comment_to = models.ForeignKey(
        Note,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    text = models.CharField(max_length=200)
    comment_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["comment_at"]