from django import forms
from cars.models import Brand, Car


class CarModelForm(forms.ModelForm):
   class Meta:
     model = Car
     fields = '__all__'


def clean_value(self):
   value = self.cleaned_data.get('value')
   if value < 20000:
          self.add_error('value', 'Valor minimo de um carro é 20.000R$')
   return value


def clean_factory_year(self):
    factory_year = self.cleaned_data.get('factory_year')
    if factory_year < 1975:
        self.add_error('factory_year', 'Não é possível cadastrar carros tão antigos')
    return factory_year