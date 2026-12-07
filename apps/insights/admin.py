from django.contrib import admin

from .models import Article, ArticleCategory, ArticleTag


@admin.register(ArticleCategory)
class ArticleCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "display_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")


@admin.register(ArticleTag)
class ArticleTagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    search_fields = ("name",)
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "status",
        "author_name",
        "published_at",
        "is_featured",
    )

    list_filter = (
        "status",
        "category",
        "is_featured",
        "allow_comments",
    )

    search_fields = ("title", "excerpt", "content", "author_name")

    prepopulated_fields = {"slug": ("title",)}

    filter_horizontal = ("tags",)

    readonly_fields = ("created_at", "updated_at")

    date_hierarchy = "published_at"

    fieldsets = (
        ("Article Information", {
            "fields": (
                "title",
                "slug",
                "category",
                "tags",
                "excerpt",
                "content",
                "cover_image",
            )
        }),
        ("Author and Publishing", {
            "fields": (
                "author_name",
                "status",
                "published_at",
                "is_featured",
                "allow_comments",
            )
        }),
        ("SEO Settings", {
            "fields": (
                "seo_title",
                "seo_description",
            ),
            "classes": ("collapse",),
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )