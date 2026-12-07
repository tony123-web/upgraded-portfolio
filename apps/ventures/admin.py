from django.contrib import admin

from .models import Venture, VentureDivision, VentureService


class VentureServiceInline(admin.TabularInline):
    model = VentureService
    extra = 1


class VentureDivisionInline(admin.StackedInline):
    model = VentureDivision
    extra = 1
    show_change_link = True


@admin.register(Venture)
class VentureAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "status",
        "is_featured",
        "is_published",
        "display_order",
    )

    list_filter = ("status", "is_featured", "is_published")

    search_fields = ("name", "tagline", "short_description")

    prepopulated_fields = {"slug": ("name",)}

    inlines = [VentureDivisionInline]

    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Basic Information", {
            "fields": (
                "name",
                "slug",
                "tagline",
                "short_description",
                "overview",
            )
        }),
        ("Branding and Website", {
            "fields": ("logo", "website_url")
        }),
        ("Status and Publishing", {
            "fields": (
                "status",
                "start_date",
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


@admin.register(VentureDivision)
class VentureDivisionAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "venture",
        "status",
        "is_featured",
        "is_published",
        "display_order",
    )

    list_filter = ("venture", "status", "is_featured", "is_published")

    search_fields = ("name", "venture__name", "short_description")

    prepopulated_fields = {"slug": ("name",)}

    inlines = [VentureServiceInline]

    readonly_fields = ("created_at", "updated_at")


@admin.register(VentureService)
class VentureServiceAdmin(admin.ModelAdmin):
    list_display = ("name", "division", "is_active", "display_order")

    list_filter = ("division", "is_active")

    search_fields = ("name", "division__name")

    readonly_fields = ("created_at", "updated_at")