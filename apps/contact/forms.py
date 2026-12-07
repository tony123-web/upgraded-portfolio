
from django import forms

from .models import Inquiry


class InquiryForm(forms.ModelForm):

    class Meta:
        model = Inquiry
        fields = [
            "name",
            "email",
            "inquiry_type",
            "subject",
            "message",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Your full name",
            }),
            "email": forms.EmailInput(attrs={
                "placeholder": "Your email address",
            }),
            "subject": forms.TextInput(attrs={
                "placeholder": "What would you like to discuss?",
            }),
            "message": forms.Textarea(attrs={
                "placeholder": "Tell me a little about your inquiry...",
                "rows": 5,
            }),
        }
