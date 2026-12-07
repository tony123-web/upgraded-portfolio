from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import Article


def article_list(request):
    articles = Article.objects.filter(
        status="published",
        published_at__lte=timezone.now(),
    ).select_related(
        "category",
    ).prefetch_related(
        "tags",
    ).order_by(
        "-published_at",
    )

    return render(request, "insights/article_list.html", {
        "articles": articles,
    })


def article_detail(request, slug):
    article = get_object_or_404(
        Article.objects.select_related(
            "category",
        ).prefetch_related(
            "tags",
        ),
        slug=slug,
        status="published",
        published_at__lte=timezone.now(),
    )

    return render(request, "insights/article_detail.html", {
        "article": article,
    })