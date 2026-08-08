from django.forms import ModelForm
from django import forms

from app.models import Artwork


class ArtForm(ModelForm):
    class Meta:
        model = Artwork
        exclude = ('artist',)
        widgets = {
            'date_created': forms.DateInput(attrs={'type': 'date'})
        }

    def __init__(self, *args, **kwargs):
        super(ArtForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
