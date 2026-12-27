from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('post/', views.post_form, name='post'),
    path('account/<int:user_id>/', views.account, name='account'),
    path('chatlist/', views.chat_list, name='chat_list'),
    path('chatroom/<int:user_id>', views.chat_room, name='chat_room'),
    path("post/<int:post_id>/delete/", views.post_delete, name="post_delete"),
    path('post/<int:post_id>/like/', views.like, name='like'),
    #検索用のurl(アクセスすると検索結果が返ってくる)
    path('chat_list/search/', views.user_search, name='user_search'),
    path('login/',views.LoginView.as_view(), name="login"),
    path('signup/',views.signup,name='signup')
]
