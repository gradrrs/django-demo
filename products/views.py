from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Product

def get_user_role(user):
    try:
        return user.userprofile.role
    except:
        return 'guest'

def check_access(user, allowed_roles):
    return get_user_role(user) in allowed_roles

def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/list.html', {
        'products': products,
        'user_role': get_user_role(request.user) if request.user.is_authenticated else 'guest'
    })

@login_required
def product_list_filtered(request):
    if not check_access(request.user, ['manager', 'admin']):
        return redirect('product_list')
    
    products = Product.objects.all()
    
    category = request.GET.get('category')
    if category:
        products = products.filter(category__icontains=category)
    
    search = request.GET.get('search')
    if search:
        products = products.filter(name__icontains=search)
    
    sort = request.GET.get('sort')
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'name':
        products = products.order_by('name')
    
    return render(request, 'products/filtered.html', {
        'products': products,
        'user_role': get_user_role(request.user)
    })