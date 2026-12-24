from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", views.post_list, name="list"),
    path("new/", views.post_create, name="create"),
    path("authors/<str:username>/", views.author_posts, name="author_posts"),
    path("<slug:slug>/edit/", views.post_edit, name="edit"),
    path("<slug:slug>/delete/", views.post_delete, name="delete"),
    path("<slug:slug>/", views.post_detail, name="detail"),
]
