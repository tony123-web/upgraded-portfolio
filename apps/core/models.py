import uuid
from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Profile(TimeStampedModel):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    full_name = models.CharField(max_length=150)
    professional_title = models.CharField(max_length=200)
    headline = models.CharField(max_length=250)
    short_bio = models.TextField()
    about = models.TextField(blank=True)

    profile_image = models.ImageField(
        upload_to="profile/",
        blank=True,
        null=True
    )

    location = models.CharField(max_length=150, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name


class Education(TimeStampedModel):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    institution = models.CharField(max_length=200)
    qualification = models.CharField(max_length=200)
    field_of_study = models.CharField(max_length=200)

    start_date = models.DateField()
    end_date = models.DateField(
        blank=True,
        null=True
    )

    is_current = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-start_date"]
        verbose_name_plural = "Education"

    def __str__(self):
        return f"{self.qualification} - {self.institution}"


class SkillCategory(TimeStampedModel):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    name = models.CharField(max_length=100)
    slug = models.SlugField(
        max_length=120,
        unique=True,
        blank=True
    )

    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]
        verbose_name_plural = "Skill categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Skill(TimeStampedModel):
    PROFICIENCY_CHOICES = [
        ("beginner", "Beginner"),
        ("working", "Working Knowledge"),
        ("proficient", "Proficient"),
        ("advanced", "Advanced"),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    category = models.ForeignKey(
        SkillCategory,
        on_delete=models.PROTECT,
        related_name="skills"
    )

    name = models.CharField(max_length=120)
    proficiency = models.CharField(
        max_length=20,
        choices=PROFICIENCY_CHOICES,
        default="beginner"
    )

    description = models.CharField(
        max_length=250,
        blank=True
    )

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "name"]
        constraints = [
            models.UniqueConstraint(
                fields=["category", "name"],
                name="unique_skill_name_per_category"
            )
        ]

    def __str__(self):
        return self.name


class Experience(TimeStampedModel):
    EXPERIENCE_TYPES = [
        ("employment", "Employment"),
        ("freelance", "Freelance"),
        ("entrepreneurship", "Entrepreneurship"),
        ("teaching", "Teaching"),
        ("technical", "Technical Experience"),
        ("internship", "Internship"),
    ]

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)

    experience_type = models.CharField(
        max_length=30,
        choices=EXPERIENCE_TYPES
    )

    location = models.CharField(max_length=150, blank=True)

    start_date = models.DateField()
    end_date = models.DateField(
        blank=True,
        null=True
    )

    is_current = models.BooleanField(default=False)
    description = models.TextField()
    achievements = models.TextField(blank=True)

    display_order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.title} - {self.organization}"


class SocialLink(TimeStampedModel):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    platform = models.CharField(max_length=100)
    url = models.URLField(max_length=500)
    icon = models.CharField(max_length=50, blank=True)

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "platform"]

    def __str__(self):
        return self.platform


class SiteSettings(TimeStampedModel):
    site_name = models.CharField(
        max_length=150,
        default="Armstrong Anthony"
    )

    site_description = models.TextField(blank=True)

    logo = models.ImageField(
        upload_to="site/",
        blank=True,
        null=True
    )

    favicon = models.ImageField(
        upload_to="site/",
        blank=True,
        null=True
    )

    linkall_url = models.URLField(
        max_length=500,
        blank=True
    )

    contact_email = models.EmailField(blank=True)

    resume = models.FileField(
        upload_to="resume/",
        blank=True,
        null=True
    )

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.site_name
