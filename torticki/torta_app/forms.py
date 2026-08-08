from django.forms import ModelForm

from torta_app.models import Cake


class TortaForm(ModelForm):
    class Meta:
        model = Cake
        exclude = ('baker',)

    def __init__(self, *args, **kwargs):
        super(TortaForm, self).__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs['class'] = 'form-control'
