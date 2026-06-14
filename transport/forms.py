from django import forms
from .models import Bus
from .widgets import IndianNumberInput  # 👈 import the widget

class BusAdminForm(forms.ModelForm):
    class Meta:
        model = Bus
        fields = '__all__'
        widgets = {
            'purchase_value': IndianNumberInput(attrs={
                'style': 'width: 200px;',
                'placeholder': 'Enter amount'
            }),
        }