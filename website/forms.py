from django import forms
from django.contrib.auth.models import User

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


class CustomerRegisterForm(forms.Form):
    """Customer signup form: customer email/password se account banata hai."""

    full_name = forms.CharField(
        max_length=120,
        widget=forms.TextInput(
            attrs={"placeholder": "Your full name", "class": "form-control"}
        ),
    )
    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={"placeholder": "Your email address", "class": "form-control"}
        )
    )
    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(
            attrs={"placeholder": "Create password", "class": "form-control"}
        ),
    )

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(username=email).exists() or User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email


class CustomerEmailLoginForm(forms.Form):
    """Customer login form: username ki jagah email/password use karta hai."""

    email = forms.EmailField(
        widget=forms.EmailInput(
            attrs={"placeholder": "Your email address", "class": "form-control"}
        )
    )
    password = forms.CharField(
        widget=forms.PasswordInput(
            attrs={"placeholder": "Your password", "class": "form-control"}
        )
    )
