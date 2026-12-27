from django import forms
from django.core.exceptions import ValidationError
from .models import Product
from .validators import validate_forbidden_words


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'image', 'category', 'price']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, field in self.fields.items():
            css_class = 'form-min'

            if isinstance(field.widget, (forms.CheckboxInput, forms.RadioSelect)):
                css_class = 'form-check'

            existing = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{existing} {css_class}'.strip()

            field.widget.attrs.setdefault('autocomplete', 'off')

        self.fields['name'].widget.attrs.update({'class': 'form-control',
            'placeholder': 'Например, iPhone 15',
        })
        self.fields['description'].widget.attrs.update({'class': 'form-control',
            'placeholder': 'Подробное описание товара',
            'rows': 5,
        })
        self.fields['price'].widget.attrs.update({'class': 'form-control',
            'placeholder': '0.00',
            'step': '0.01',
            'min': '0',
        })

    def clean_name(self):
        name = self.cleaned_data.get('name', '')
        validate_forbidden_words(name)
        return name

    def clean_description(self):
        description = self.cleaned_data.get('description', '')
        validate_forbidden_words(description)
        return description

    def clean_price(self):
        price = self.cleaned_data.get('price')

        if price is None:
            raise ValidationError('Укажите цену товара.')

        if price < 0:
            raise ValidationError(
                'Цена не может быть отрицательной.',
                code='negative_price',
            )
        if price == 0:
            pass

        return price