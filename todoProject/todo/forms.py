from django import forms

from .models import Product

class ProductForm(forms.Form):
    productList = forms.ModelChoiceField(queryset=Product.objects.all(),label='select your product')