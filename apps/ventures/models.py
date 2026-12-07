import uuid

from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Venture(TimeStampedModel):

    STATUS_CHOICES = [
        ("idea", "Idea"),
        ("developing", "In Development"),
        ("active", "Active"),
        ("paused", "Paused"),
        ("closed", "Closed"),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        unique=True,
        blank=True
    )

    tagline = models.CharField(max_length=250, blank=True)

    short_description = models.CharField(max_length=300)

    overview = models.TextField()

    logo = models.ImageField(
        upload_to="ventures/logos/",
        blank=True,
        null=True
    )

    website_url = models.URLField(max_length=500, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="developing"
    )

    start_date = models.DateField(blank=True, null=True)

    is_featured = models.BooleanField(default=False)

    is_published = models.BooleanField(default=False)

    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Venture"
        verbose_name_plural = "Ventures"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class VentureDivision(TimeStampedModel):

    STATUS_CHOICES = [
        ("idea", "Idea"),
        ("developing", "In Development"),
        ("active", "Active"),
        ("paused", "Paused"),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    venture = models.ForeignKey(
        Venture,
        on_delete=models.CASCADE,
        related_name="divisions"
    )

    name = models.CharField(max_length=200)

    slug = models.SlugField(
        max_length=220,
        blank=True
    )

    tagline = models.CharField(max_length=250, blank=True)

    short_description = models.CharField(max_length=300)

    description = models.TextField()

    logo = models.ImageField(
        upload_to="ventures/divisions/",
        blank=True,
        null=True
    )

    website_url = models.URLField(max_length=500, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="developing"
    )

    is_featured = models.BooleanField(default=False)

    is_published = models.BooleanField(default=False)

    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Venture Division"
        verbose_name_plural = "Venture Divisions"
        constraints = [
            models.UniqueConstraint(
                fields=["venture", "slug"],
                name="unique_venture_division_slug"
            )
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} ({self.venture.name})"


class VentureService(TimeStampedModel):

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    division = models.ForeignKey(
        VentureDivision,
        on_delete=models.CASCADE,
        related_name="services"
    )

    name = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    display_order = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name = "Venture Service"
        verbose_name_plural = "Venture Services"

    def __str__(self):
        return f"{self.name} - {self.division.name}"