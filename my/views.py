from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category, CartItem
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def home(request):

    categories = Category.objects.all()
    products = Product.objects.all()
    cart_count = CartItem.objects.count()

    return render(
        request,
        'home.html',
        {
            'categories': categories,
            'products': products,
            'cart_count': cart_count,
        }
    )


def category(request, category_id):
    category = Category.objects.get(id=category_id)
    products = Product.objects.filter(category=category)

    return render(request, 'category.html', {
        'category': category,
        'products': products,
    })


def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)

    return render(request, 'product_detail.html', {
        'product': product,
    })


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key

    cart_item, created = CartItem.objects.get_or_create(
        session_key=session_key,
        product=product
    )

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')

def cart(request):
    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key

    cart_items = CartItem.objects.filter(
        session_key=session_key
    )

    total = sum(
        item.total_price()
        for item in cart_items
    )

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
    })


def remove_from_cart(request, item_id):
    item = CartItem.objects.get(id=item_id)
    item.delete()
    return redirect('cart')


from .models import Order

def checkout(request):

    cart_items = CartItem.objects.all()

    total = sum(item.total_price() for item in cart_items)

    if request.method == "POST":

        Order.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            address=request.POST['address'],
            total_amount=total
        )

        cart_items.delete()

        return render(request, 'order_success.html')

    return render(
        request,
        'checkout.html',
        {'total': total}
    )


def register(request):

    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('login')

    return render(request, 'register.html')

def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('/')

    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('/')

def search(request):

    query = request.GET.get('q', '')

    products = Product.objects.filter(
        name__icontains=query
    )

    related_products = Product.objects.exclude(
        name__icontains=query
    )[:8]

    return render(
        request,
        'search.html',
        {
            'products': products,
            'related_products': related_products,
            'query': query,
        }
    )



def increase_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)

    item.quantity += 1
    item.save()

    return redirect('cart')


def decrease_quantity(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')


def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id)
    item.delete()

    return redirect('cart')



def download_app(request):
    return render(request, 'download_app.html')


def supplier(request):
    return render(request, 'supplier.html')


def help_page(request):
    return render(request, 'help.html')



