from django import forms
from .models import Entry

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text': ''}  # no field label
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
