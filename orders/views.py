from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order
from products.views import get_user_role, check_access

@login_required
def order_list(request):
    if not check_access(request.user, ['manager', 'admin']):
        return redirect('product_list')
    
    orders = Order.objects.all()
    
    status = request.GET.get('status')
    if status:
        orders = orders.filter(status=status)
    
    return render(request, 'orders/list.html', {
        'orders': orders,
        'user_role': get_user_role(request.user)
    })

@login_required
def order_admin(request):
    if not check_access(request.user, ['admin']):
        return redirect('order_list')
    
    return render(request, 'orders/admin.html', {
        'user_role': get_user_role(request.user)
    })