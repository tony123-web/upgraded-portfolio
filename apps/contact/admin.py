from django.contrib import admin

from .models import Inquiry


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "inquiry_type",
        "subject",
        "status",
        "created_at",
    )

    list_filter = (
        "inquiry_type",
        "status",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "subject",
        "message",
    )

    readonly_fields = (
        "id",
        "created_at",
        "updated_at",
    )

    list_per_page = 25

    fieldsets = (
        ("Sender Information", {
            "fields": (
                "name",
                "email",
                "inquiry_type",
            )
        }),
        ("Message", {
            "fields": (
                "subject",
                "message",
            )
        }),
        ("Management", {
            "fields": (
                "status",
                "admin_notes",
            )
        }),
        ("Record Information", {
            "fields": (
                "id",
                "created_at",
                "updated_at",
            ),
            "classes": ("collapse",),
        }),
    )