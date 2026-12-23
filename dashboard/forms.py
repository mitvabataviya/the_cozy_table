
from django import forms
from .models import FoodItem, RestaurantTable, Offer


# FOOD ITEM FORM
class FoodItemForm(forms.ModelForm):

    CATEGORY_CHOICES = [
        ('Pizza', 'Pizza'),
        ('Burger', 'Burger'),
        ('Pasta', 'Pasta'),
        ('Salads', 'Salads'),
        ('Desserts', 'Desserts'),
        ('Beverages', 'Beverages'),
    ]

    category = forms.ChoiceField(
        choices=CATEGORY_CHOICES,
        widget=forms.Select()
    )

    class Meta:
        model = FoodItem

        fields = [
            'name',
            'description',
            'price',
            'category',
            'image_url',
            'is_available',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter food name'
            }),

            'description': forms.Textarea(attrs={
                'placeholder': 'Enter food description',
                'rows': 4
            }),

            'price': forms.NumberInput(attrs={
                'placeholder': 'Enter price'
            }),

            'image_url': forms.URLInput(attrs={
                'placeholder': 'Enter image URL'
            }),
        }


# RESTAURANT TABLE FORM
class RestaurantTableForm(forms.ModelForm):

    class Meta:
        model = RestaurantTable

        fields = [
            'table_number',
            'capacity',
            'is_available'
        ]


# OFFER FORM
class OfferForm(forms.ModelForm):

    class Meta:
        model = Offer

        fields = [
            'title',
            'description',
            'discount_percentage',
            'is_active',
            'start_date',
            'end_date',
        ]

        widgets = {
            'start_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'end_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }
