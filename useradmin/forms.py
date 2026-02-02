from django import forms
from core.models import Product


class AddProductForm(forms.ModelForm):

    title = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Product Title",
                "class": "form-control"
            }
        )
    )

    description = forms.CharField(
        widget=forms.Textarea(
            attrs={
                "placeholder": "Product Description",
                "class": "form-control",
                "rows": 4
            }
        )
    )

    price = forms.DecimalField(
        widget=forms.NumberInput(
            attrs={
                "placeholder": "Sale Price",
                "class": "form-control"
            }
        )
    )

    old_price = forms.DecimalField(
        required=False,
        widget=forms.NumberInput(
            attrs={
                "placeholder": "Old Price",
                "class": "form-control"
            }
        )
    )

    type = forms.CharField(
        widget=forms.TextInput(
            attrs={
                "placeholder": "Type of product e.g organic cream",
                "class": "form-control"
            }
        )
    )

    stock_count = forms.IntegerField(
        widget=forms.NumberInput(
            attrs={
                "placeholder": "How many are in stock?",
                "class": "form-control"
            }
        )
    )

    life = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "placeholder": "How long would this product live?",
                "class": "form-control"
            }
        )
    )

    # ✅ FIXED mfd FIELD
    mfd = forms.DateField(
        required=False,
        input_formats=["%Y-%m-%d", "%d-%m-%Y", "%y-%m-%d", "%d-%m-%y"],
        widget=forms.DateInput(
            attrs={
                "placeholder": "e.g: 22-11-02",
                "class": "form-control",
                "type": "date"
            }
        )
    )

    tags = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Tags",
                "class": "form-control"
            }
        )
    )

    image = forms.ImageField(
        required=False,
        widget=forms.FileInput(
            attrs={
                "class": "form-control"
            }
        )
    )

    class Meta:
        model = Product
        fields = [
            "title",
            "image",
            "description",
            "price",
            "old_price",
            "specifications",
            "type",
            "stock_count",
            "life",
            "mfd",
            "tags",
            "digital",
            "category",
        ]
