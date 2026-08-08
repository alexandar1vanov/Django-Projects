from django import forms
from django.forms import ModelForm

from app.models import Nedviznost, Feature


class EstateForm(ModelForm):
    features = forms.ModelMultipleChoiceField(
        queryset=Feature.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Nedviznost
        exclude = ('agent',)
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'})
        }

    def __init__(self, *args, **kwargs):
        super(EstateForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if field_name != 'features':  # don't apply form-control to checkboxes
                field.widget.attrs['class'] = 'form-control'
