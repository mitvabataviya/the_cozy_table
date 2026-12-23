from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_home, name='dashboard'),

    # Food Items
    path('food-items/', views.food_items, name='food_items'),
    path('food-add/', views.food_add, name='food_add'),
    path('food-edit/<int:food_id>/', views.food_edit, name='food_edit'),
    path('food-delete/<int:food_id>/', views.food_delete, name='food_delete'),

    # Orders
    path('orders/', views.orders, name='orders'),
    path(
        'order-update/<int:order_id>/',
        views.update_order_status,
        name='update_order_status'
    ),

    # Tables
    path('tables/', views.tables, name='tables'),
    path('table-add/', views.table_add, name='table_add'),
    path('table-edit/<int:table_id>/', views.table_edit, name='table_edit'),
    path('table-delete/<int:table_id>/', views.table_delete, name='table_delete'),

    # Offers
    path('offers/', views.offers, name='offers'),
    path('offer-add/', views.offer_add, name='offer_add'),
    path('offer-edit/<int:offer_id>/', views.offer_edit, name='offer_edit'),
    path('offer-delete/<int:offer_id>/', views.offer_delete, name='offer_delete'),
]