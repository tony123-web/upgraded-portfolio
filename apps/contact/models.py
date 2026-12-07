import uuid

from django.db import models


class Inquiry(models.Model):

    INQUIRY_TYPES = [
        ("employment", "Employment Opportunity"),
        ("freelance", "Software Development"),
        ("engineering", "Engineering Collaboration"),
        ("education", "Training and Education"),
        ("business", "Business Partnership"),
        ("general", "General Inquiry"),
    ]

    STATUS_CHOICES = [
        ("new", "New"),
        ("in_progress", "In Progress"),
        ("responded", "Responded"),
        ("closed", "Closed"),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=150)

    email = models.EmailField()

    inquiry_type = models.CharField(
        max_length=30,
        choices=INQUIRY_TYPES,
        default="general"
    )

    subject = models.CharField(max_length=200)

    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    admin_notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Inquiry"
        verbose_name_plural = "Inquiries"

    def __str__(self):
        return f"{self.name} - {self.subject}"