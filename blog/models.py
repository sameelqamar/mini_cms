from django.db import models
from django.conf import settings
from django.db import models

class Post(models.Model):
    DRAFT = "draft"
    REVIEW = "review"
    PUBLISHED = "published"
    STATUS_CHOICES = [
        (DRAFT, "Draft"),
        (REVIEW, "In Review"),
        (PUBLISHED, "Published"),
    ]

    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]  # newest post first
        # a custom permission, only editors will get it (Step 6)
        permissions = [("publish_post", "Can publish post")]

    def __str__(self):
        return self.title


from django.db import models


class ActivityHistory(models.Model):
    message = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.message

    

