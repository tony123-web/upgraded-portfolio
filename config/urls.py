from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("apps.core.urls")),
    path("contact/", include("apps.contact.urls")),
    path("projects/", include("apps.projects.urls")),
    path("ventures/", include("apps.ventures.urls")),
    path("insights/", include("apps.insights.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )