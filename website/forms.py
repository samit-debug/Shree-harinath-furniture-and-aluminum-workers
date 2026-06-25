from django import forms

from .models import ContactLead


class ContactLeadForm(forms.ModelForm):
    """Website contact form ko database ContactLead model se connect karta hai."""

    class Meta:
        model = ContactLead
        fields = ["name", "phone", "service_needed", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={"placeholder": "Your name", "class": "form-control"}
            ),
            "phone": forms.TextInput(
                attrs={"placeholder": "Mobile number", "class": "form-control"}
            ),
            "service_needed": forms.TextInput(
                attrs={
                    "placeholder": "Example: aluminium window, sofa, kitchen work",
                    "class": "form-control",
                }
            ),
            "message": forms.Textarea(
                attrs={
                    "placeholder": "Tell us about your work requirement",
                    "class": "form-control",
                    "rows": 4,
                }
            ),
        }
