
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db import transaction

from dashboard.models import (
    FoodItem,
    Order,
    OrderItem,
    RestaurantTable
)


# MENU PAGE

def menu_page(request):

    categories = [
        'Pizza',
        'Burger',
        'Pasta',
        'Salads',
        'Desserts',
        'Beverages',
    ]

    food_items = FoodItem.objects.filter(is_available=True)

    selected_category = request.GET.get('category')

    if selected_category in categories:
        food_items = food_items.filter(category=selected_category)
    else:
        selected_category = ''

    food_items = food_items.order_by('name')

    context = {
        'food_items': food_items,
        'categories': categories,
        'selected_category': selected_category,
    }

    return render(request, 'menu/menu.html', context)


# ADD TO CART

@login_required(login_url='login')
@require_POST
def add_to_cart(request, food_id):

    food_item = get_object_or_404(
        FoodItem,
        id=food_id,
        is_available=True
    )

    cart = request.session.get('cart', {})

    food_id = str(food_item.id)

    cart[food_id] = cart.get(food_id, 0) + 1

    request.session['cart'] = cart

    messages.success(
        request,
        f'{food_item.name} added to your cart!'
    )

    return redirect('menu')


# CART PAGE

@login_required(login_url='login')
def cart_page(request):

    cart = request.session.get('cart', {})

    cart_items = []
    grand_total = 0

    for food_id, quantity in cart.items():

        food_item = FoodItem.objects.filter(
            id=food_id,
            is_available=True
        ).first()

        if food_item:

            total = food_item.price * quantity

            cart_items.append({
                'food_item': food_item,
                'quantity': quantity,
                'total': total,
            })

            grand_total += total

    context = {
        'cart_items': cart_items,
        'grand_total': grand_total,
    }

    return render(request, 'menu/cart.html', context)


# UPDATE CART QUANTITY

@login_required(login_url='login')
@require_POST
def update_cart(request, food_id):

    cart = request.session.get('cart', {})

    food_id = str(food_id)

    if food_id in cart:

        quantity = request.POST.get('quantity', '1')

        if quantity.isdecimal():

            quantity = int(quantity)

            if quantity > 0:
                cart[food_id] = quantity
            else:
                cart.pop(food_id)

            request.session['cart'] = cart

            messages.success(
                request,
                'Cart updated successfully!'
            )

    return redirect('cart')


# REMOVE ITEM FROM CART

@login_required(login_url='login')
@require_POST
def remove_from_cart(request, food_id):

    cart = request.session.get('cart', {})

    food_id = str(food_id)

    if food_id in cart:

        cart.pop(food_id)

        request.session['cart'] = cart

        messages.success(
            request,
            'Item removed from your cart!'
        )

    return redirect('cart')


# CHECKOUT PAGE

@login_required(login_url='login')
def checkout_page(request):

    cart = request.session.get('cart', {})

    cart_items = []
    grand_total = 0

    for food_id, quantity in cart.items():

        food_item = FoodItem.objects.filter(
            id=food_id,
            is_available=True
        ).first()

        if food_item and quantity > 0:

            total = food_item.price * quantity

            cart_items.append({
                'food_item': food_item,
                'quantity': quantity,
                'total': total,
            })

            grand_total += total

    if not cart_items:
        messages.error(request, 'Your cart is empty!')
        return redirect('cart')

    available_tables = RestaurantTable.objects.filter(
        is_available=True
    ).order_by('table_number')

    if request.method == 'POST':

        table_id = request.POST.get('table')

        table = None

        if table_id:
            table = RestaurantTable.objects.filter(
                id=table_id,
                is_available=True
            ).first()

            if not table:
                messages.error(
                    request,
                    'This table is no longer available. Please try again.'
                )
                return redirect('checkout')

        elif available_tables.exists():
            messages.error(
                request,
                'Please select an available table.'
            )
            return redirect('checkout')

        if table:
            order_status = 'Pending'
        else:
            order_status = 'Waiting'

        with transaction.atomic():

            order = Order.objects.create(
                customer=request.user,
                table=table,
                total_amount=grand_total,
                status=order_status
            )

            for item in cart_items:

                OrderItem.objects.create(
                    order=order,
                    food_item=item['food_item'],
                    quantity=item['quantity'],
                    price=item['food_item'].price
                )

            if table:
                table.is_available = False
                table.save()

        request.session['cart'] = {}

        if table:
            messages.success(
                request,
                f'Your Order #{order.id} has been placed successfully!'
            )
        else:
            messages.success(
                request,
                f'Your Order #{order.id} has been added to the Waiting List!'
            )

        return redirect('menu')

    context = {
        'cart_items': cart_items,
        'grand_total': grand_total,
        'available_tables': available_tables,
    }

    return render(request, 'menu/checkout.html', context)
