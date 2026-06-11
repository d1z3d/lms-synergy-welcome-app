from django import forms

from .models import UserName


class UserNameForm(forms.ModelForm):
    class Meta:
        model = UserName
        fields = ["name"]
        labels = {"name": "Ваше имя"}
        error_messages = {
            "name": {
                "required": "Пожалуйста, введите имя.",
            }
        }
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "placeholder": "Например, Анна",
                    "autocomplete": "given-name",
                }
            )
        }

    def clean_name(self):
        name = self.cleaned_data["name"].strip()
        if not name:
            raise forms.ValidationError("Пожалуйста, введите имя.")
        return name
