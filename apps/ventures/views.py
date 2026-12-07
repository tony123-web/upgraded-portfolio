from django.shortcuts import render, get_object_or_404
from .models import Venture


def venture_list(request):
    ventures = Venture.objects.filter(
        is_published=True,
    ).prefetch_related(
        "divisions",
    ).order_by(
        "display_order",
        "-created_at",
    )

    return render(request, "ventures/venture_list.html", {
        "ventures": ventures,
    })


def venture_detail(request, slug):
    venture = get_object_or_404(
        Venture.objects.prefetch_related("divisions"),
        slug=slug,
        is_published=True,
    )
    if venture.divisions:
        print('YESS', venture.divisions.count() )
    return render(request, "ventures/venture_detail.html", {
        "venture": venture,
    })