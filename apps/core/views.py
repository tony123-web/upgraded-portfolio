from django.shortcuts import render
from django.utils import timezone
from apps.insights.models import Article
from apps.core.models import Education, Experience, Profile, Skill,SiteSettings
from apps.projects.models import Project
from apps.ventures.models import Venture
from django.contrib.auth.decorators import user_passes_test
from apps.contact.models import Inquiry


def home(request):
    featured_projects = Project.objects.filter(
        is_published=True,
        is_featured=True,
    ).prefetch_related("technologies").order_by(
        "display_order",
        "-created_at",
    )

    featured_ventures = Venture.objects.filter(
        is_published=True,
        is_featured=True,
    ).prefetch_related("divisions").order_by(
        "display_order",
        "-created_at",
    )

    featured_education = Education.objects.filter(
        is_featured=True,
    ).order_by(
        "-start_date",
    )

    featured_experience = Experience.objects.filter(
        is_featured=True,
    ).order_by(
        "-start_date"
    )
    latest_articles = Article.objects.filter(
        status="published",
        published_at__lte=timezone.now(),
    ).select_related(
        "category",
    ).prefetch_related(
        "tags",
    ).order_by(
        "-published_at",
    )[:3]

    context = {
        "featured_projects": featured_projects,
        "featured_ventures": featured_ventures,
        "featured_education": featured_education,
        "featured_experience": featured_experience,
        "latest_articles": latest_articles,
    }

    return render(request, "pages/home.html", context)


def about(request):
    profile = Profile.objects.filter(
        is_active=True,
    ).first()

    return render(
        request,
        "pages/about.html",
        {"profile": profile},
    )

def expertise(request):
    skills = Skill.objects.filter(
        is_active=True,
        category__is_active=True,
    ).select_related(
        "category",
    ).order_by(
        "category__display_order",
        "category__name",
        "display_order",
        "name",
    )

    return render(
        request,
        "pages/expertise.html",
        {"skills": skills},
    )

def experience(request):
    education = Education.objects.all().order_by("-start_date")

    experiences = Experience.objects.all().order_by(
        "-start_date",
    )

    return render(request, "pages/experience.html", {
        "education": education,
        "experiences": experiences,
    })

def resume(request):
    site_settings = SiteSettings.objects.first()

    return render(request, "pages/resume.html", {
        "site_settings": site_settings,
    })


@user_passes_test(
    lambda user: user.is_staff,
    login_url="/admin/login/",
)
def dashboard(request):
    now = timezone.now()

    # Content statistics
    total_projects = Project.objects.filter(
        is_published=True,
    ).count()

    total_articles = Article.objects.filter(
        status="published",
        published_at__lte=now,
    ).count()

    total_ventures = Venture.objects.filter(
        is_published=True,
    ).count()

    total_experiences = Experience.objects.count()

    total_skills = Skill.objects.filter(
        is_active=True,
    ).count()

    # Contact inquiries
    total_inquiries = Inquiry.objects.count()

    new_inquiries = Inquiry.objects.filter(
        status="new",
    ).count()

    recent_inquiries = Inquiry.objects.order_by(
        "-created_at",
    )[:5]

    # Recently published articles
    recent_articles = Article.objects.filter(
        status="published",
        published_at__lte=now,
    ).order_by("-published_at")[:5]

    # Website configuration
    profile = Profile.objects.filter(
        is_active=True,
    ).first()

    site_settings = SiteSettings.objects.first()

    context = {
        "total_projects": total_projects,
        "total_articles": total_articles,
        "total_ventures": total_ventures,
        "total_experiences": total_experiences,
        "total_skills": total_skills,
        "total_inquiries": total_inquiries,
        "new_inquiries": new_inquiries,
        "recent_inquiries": recent_inquiries,
        "recent_articles": recent_articles,
        "profile": profile,
        "site_settings": site_settings,
    }

    return render(request, "pages/dashboard.html", context)

