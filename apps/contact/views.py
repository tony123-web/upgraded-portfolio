
from django.contrib import messages
from django.shortcuts import render, redirect
from apps.core.models import SiteSettings
from .forms import InquiryForm


def contact(request):
    site_settings = SiteSettings.objects.first()

    if request.method == "POST":
        form = InquiryForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your message has been received. I'll get back to you soon."
            )
            return redirect("contact:contact")

    else:
        form = InquiryForm()

    return render(
        request,
        "contact/contact.html",
        {
            "form": form,
            "site_settings": site_settings,
        },
    )

