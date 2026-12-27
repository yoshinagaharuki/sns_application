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
]
