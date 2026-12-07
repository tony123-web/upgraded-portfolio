from django.contrib import admin

from .models import Project, ProjectImage, Technology


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")


class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ("image", "alt_text", "caption", "display_order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "is_featured",
        "is_published",
        "display_order",
    )

    list_filter = (
        "category",
        "status",
        "is_featured",
        "is_published",
    )

    search_fields = ("title", "short_description", "overview")

    prepopulated_fields = {"slug": ("title",)}

    filter_horizontal = ("technologies",)

    inlines = [ProjectImageInline]

    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "title",
                "slug",
                "category",
                "short_description",
                "overview",
            )
        }),
        ("Project Details", {
            "fields": (
                "problem",
                "solution",
                "role",
                "key_features",
                "technologies",
            )
        }),
        ("Media and Links", {
            "fields": (
                "thumbnail",
                "live_url",
                "github_url",
            )
        }),
        ("Timeline", {
            "fields": (
                "start_date",
                "completion_date",
                "status",
            )
        }),
        ("Publishing", {
            "fields": (
                "is_featured",
                "is_published",
                "display_order",
            )
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )


@admin.register(ProjectImage)
class ProjectImageAdmin(admin.ModelAdmin):
    list_display = ("project", "alt_text", "display_order", "created_at")
    list_filter = ("project",)
    search_fields = ("project__title", "alt_text", "caption")
    readonly_fields = ("created_at", "updated_at")