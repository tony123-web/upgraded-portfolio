from django.contrib import admin

from .models import (
    Profile,
    Education,
    SkillCategory,
    Skill,
    Experience,
    SocialLink,
    SiteSettings,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "professional_title", "is_active")
    search_fields = ("full_name", "professional_title")
    readonly_fields = ("created_at", "updated_at")

    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = (
        "institution",
        "qualification",
        "field_of_study",
        "start_date",
        "is_current",
    )
    list_filter = ("is_current", "is_featured")
    search_fields = ("institution", "qualification", "field_of_study")
    readonly_fields = ("created_at", "updated_at")


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1


@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "display_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    inlines = [SkillInline]
    readonly_fields = ("created_at", "updated_at")


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "display_order", "is_active")
    list_filter = ("category", "proficiency", "is_active")
    search_fields = ("name", "category__name")
    readonly_fields = ("created_at", "updated_at")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "organization",
        "experience_type",
        "start_date",
        "is_current",
        "is_featured",
    )
    list_filter = ("experience_type", "is_current", "is_featured")
    search_fields = ("title", "organization")
    readonly_fields = ("created_at", "updated_at")


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("platform", "url", "display_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("platform",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ("site_name", "contact_email", "updated_at")
    readonly_fields = ("created_at", "updated_at")

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()