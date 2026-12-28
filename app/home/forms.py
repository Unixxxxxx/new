from django import forms
from .models import Description


class DescriptionForm(forms.ModelForm):

    class Meta:
        model = Description

        fields = [
            'title',
            'short_description',
            'description',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter title'
            }),

            'short_description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter short description'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter full description',
                'rows': 5
            }),
        }
