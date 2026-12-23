
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test

from .models import FoodItem, Order, Offer, RestaurantTable
from .forms import FoodItemForm, RestaurantTableForm, OfferForm


# Admin Permission
def admin_required(user):
    return user.is_authenticated and user.is_staff


# Admin Dashboard
@user_passes_test(admin_required, login_url='admin_login')
def dashboard_home(request):

    total_food = FoodItem.objects.count()
    total_orders = Order.objects.count()
    total_tables = RestaurantTable.objects.count()

    total_offers = Offer.objects.filter(
        is_active=True
    ).count()

    recent_orders = Order.objects.order_by('-created_at')[:5]

    context = {
        'total_food': total_food,
        'total_orders': total_orders,
        'total_tables': total_tables,
        'total_offers': total_offers,
        'recent_orders': recent_orders,
    }

    return render(request, 'dashboard/dashboard.html', context)


# View All Food Items
@user_passes_test(admin_required, login_url='admin_login')
def food_items(request):

    foods = FoodItem.objects.all().order_by('-id')

    return render(
        request,
        'dashboard/food_items.html',
        {'foods': foods}
    )


# Add New Food Item
@user_passes_test(admin_required, login_url='admin_login')
def food_add(request):

    if request.method == 'POST':
        form = FoodItemForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('food_items')
    else:
        form = FoodItemForm()

    return render(
        request,
        'dashboard/food_form.html',
        {
            'form': form,
            'title': 'Add New Food Item',
            'button_text': 'Add Food'
        }
    )


# Edit Food Item
@user_passes_test(admin_required, login_url='admin_login')
def food_edit(request, food_id):

    food = get_object_or_404(FoodItem, id=food_id)

    if request.method == 'POST':
        form = FoodItemForm(request.POST, instance=food)

        if form.is_valid():
            form.save()
            return redirect('food_items')
    else:
        form = FoodItemForm(instance=food)

    return render(
        request,
        'dashboard/food_form.html',
        {
            'form': form,
            'title': 'Edit Food Item',
            'button_text': 'Update Food'
        }
    )


# Delete Food Item
@user_passes_test(admin_required, login_url='admin_login')
def food_delete(request, food_id):

    food = get_object_or_404(FoodItem, id=food_id)

    if request.method == 'POST':
        food.delete()

    return redirect('food_items')


# View All Orders
@user_passes_test(admin_required, login_url='admin_login')
def orders(request):

    all_orders = Order.objects.all().order_by('-created_at')

    return render(
        request,
        'dashboard/orders.html',
        {
            'orders': all_orders,
            'status_choices': Order.STATUS_CHOICES,
        }
    )


# Update Order Status
@user_passes_test(admin_required, login_url='admin_login')
def update_order_status(request, order_id):

    if request.method == 'POST':

        order = get_object_or_404(Order, id=order_id)

        new_status = request.POST.get('status')

        valid_statuses = dict(Order.STATUS_CHOICES)

        if new_status in valid_statuses:
            order.status = new_status
            order.save(update_fields=['status'])

    return redirect('orders')


# View All Tables
@user_passes_test(admin_required, login_url='admin_login')
def tables(request):

    all_tables = RestaurantTable.objects.all().order_by('table_number')

    return render(
        request,
        'dashboard/tables.html',
        {'tables': all_tables}
    )


# Add New Table
@user_passes_test(admin_required, login_url='admin_login')
def table_add(request):

    if request.method == 'POST':
        form = RestaurantTableForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('tables')
    else:
        form = RestaurantTableForm()

    return render(
        request,
        'dashboard/table_form.html',
        {
            'form': form,
            'title': 'Add New Table',
            'button_text': 'Add Table'
        }
    )


# Edit Table
@user_passes_test(admin_required, login_url='admin_login')
def table_edit(request, table_id):

    table = get_object_or_404(RestaurantTable, id=table_id)

    if request.method == 'POST':
        form = RestaurantTableForm(request.POST, instance=table)

        if form.is_valid():
            form.save()
            return redirect('tables')
    else:
        form = RestaurantTableForm(instance=table)

    return render(
        request,
        'dashboard/table_form.html',
        {
            'form': form,
            'title': 'Edit Table',
            'button_text': 'Update Table'
        }
    )


# Delete Table
@user_passes_test(admin_required, login_url='admin_login')
def table_delete(request, table_id):

    table = get_object_or_404(RestaurantTable, id=table_id)

    if request.method == 'POST':
        table.delete()

    return redirect('tables')


# View All Offers
@user_passes_test(admin_required, login_url='admin_login')
def offers(request):

    all_offers = Offer.objects.all().order_by('-id')

    return render(
        request,
        'dashboard/offers.html',
        {'offers': all_offers}
    )


# Add New Offer
@user_passes_test(admin_required, login_url='admin_login')
def offer_add(request):

    if request.method == 'POST':
        form = OfferForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('offers')
    else:
        form = OfferForm()

    return render(
        request,
        'dashboard/offer_form.html',
        {
            'form': form,
            'title': 'Add New Offer',
            'button_text': 'Add Offer'
        }
    )


# Edit Offer
@user_passes_test(admin_required, login_url='admin_login')
def offer_edit(request, offer_id):

    offer = get_object_or_404(Offer, id=offer_id)

    if request.method == 'POST':
        form = OfferForm(request.POST, instance=offer)

        if form.is_valid():
            form.save()
            return redirect('offers')
    else:
        form = OfferForm(instance=offer)

    return render(
        request,
        'dashboard/offer_form.html',
        {
            'form': form,
            'title': 'Edit Offer',
            'button_text': 'Update Offer'
        }
    )


# Delete Offer
@user_passes_test(admin_required, login_url='admin_login')
def offer_delete(request, offer_id):

    offer = get_object_or_404(Offer, id=offer_id)

    if request.method == 'POST':
        offer.delete()

    return redirect('offers')
