from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("new/", views.create_post, name="create_post"),
    path("mine/", views.my_posts, name="my_posts"),
    path("review/", views.review_queue, name="review_queue"),
    path("submit/<int:post_id>/", views.submit_post, name="submit_post"),
    path("review/<int:post_id>/<str:action>/", views.review_post, name="review_post"),

]
 