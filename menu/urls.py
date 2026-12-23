
from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_page, name='menu'),

    path(
        'add-to-cart/<int:food_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    path(
        'cart/',
        views.cart_page,
        name='cart'
    ),

    path(
        'update-cart/<int:food_id>/',
        views.update_cart,
        name='update_cart'
    ),

    path(
        'remove-from-cart/<int:food_id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

    path(
        'checkout/',
        views.checkout_page,
        name='checkout'
    ),
]
