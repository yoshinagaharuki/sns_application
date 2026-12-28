from django.urls import path
from . import views

urlpatterns = [
    path("home/", views.home, name="home"),
    path("post/", views.post_form, name="post"),
    path("account/<int:user_id>/", views.account, name="account"),
    path("chatlist/", views.chat_list, name="chat_list"),
    path("chatroom/<int:user_id>", views.chat_room, name="chat_room"),
    path("post/<int:post_id>/delete/", views.post_delete, name="post_delete"),
    path("post/<int:post_id>/like/", views.like, name="like"),
    # 検索用のurl(アクセスすると検索結果が返ってくる)
    path("chat_list/search/", views.user_search, name="user_search"),
    path("notes/", views.notes, name="notes"),
    path("notes/create/", views.note_create, name="note_create"),
    path("notes/<int:note_id>/delete/", views.note_delete, name="note_delete"),
    path("notes/<int:note_id>/like/", views.note_like, name="note_like"),
    path("notes/<int:note_id>/comment/", views.note_comment, name="note_comment"),
    path("login/", views.LoginView.as_view(), name="login"),
    path("signup/", views.signup, name="signup"),
]