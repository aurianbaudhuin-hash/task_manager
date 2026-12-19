from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import Task


class BootstrapFormMixin:
    """Apply Bootstrap styling to every field of the form."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"


class LoginForm(BootstrapFormMixin, AuthenticationForm):
    pass


class SignUpForm(BootstrapFormMixin, UserCreationForm):
    pass


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ["title", "description", "due_date", "status", "comment", "owner"]
        widgets = {
            "title": forms.TextInput(
                attrs={"class": "form-control", "placeholder": " "}
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": " ",
                    "style": "height: 100px",
                }
            ),
            "due_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}, format="%Y-%m-%d"
            ),
            "status": forms.Select(attrs={"class": "form-select"}),
            "owner": forms.Select(attrs={"class": "form-select"}),
            "comment": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": " ",
                    "style": "height: 100px",
                }
            ),
        }
