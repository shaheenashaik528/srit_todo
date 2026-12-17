from django import forms

from .models import DiaryEntry


class DiaryEntryForm(forms.ModelForm):
    class Meta:
        model = DiaryEntry
        fields = ["title", "body", "mood", "entry_date"]
        widgets = {
            "title": forms.TextInput(attrs={"maxlength": 180}),
            "body": forms.Textarea(attrs={"rows": 5}),
            "entry_date": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_title(self):
        title = self.cleaned_data["title"].strip()
        if not title:
            raise forms.ValidationError("Give your entry a title.")
        return title

    def clean_body(self):
        body = self.cleaned_data["body"].strip()
        if not body:
            raise forms.ValidationError("Write a few words before saving.")
        return body
