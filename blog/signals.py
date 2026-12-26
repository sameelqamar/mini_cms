from django.contrib.auth.signals import user_logged_in
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import ActivityHistory, Post


@receiver(post_save, sender=Post)
def log_post_saved(sender, instance, created, **kwargs):
    action = "created" if created else f"changed to {instance.status}"
    ActivityHistory.objects.create(message=f"Post '{instance.title}' {action}")


@receiver(user_logged_in)
def log_user_login(sender, request, user, **kwargs):
    ActivityHistory.objects.create(message=f"{user.username} logged in")

    