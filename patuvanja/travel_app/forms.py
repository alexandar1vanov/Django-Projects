from django import forms

from travel_app.models import Travel


class TravelForm(forms.ModelForm):
    class Meta:
        model = Travel
        exclude = ('tour_guide',)

    def __init__(self, *args, **kwargs):
        super(TravelForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
