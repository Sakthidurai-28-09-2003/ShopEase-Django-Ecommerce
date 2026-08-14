from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('category/<int:category_id>/', views.category, name='category'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path(
    'cart/remove/<int:item_id>/',
    views.remove_from_cart,
    name='remove_from_cart'
),
    path(
    'checkout/',
    views.checkout,
    name='checkout'
),

path('login/', views.user_login, name='login'),
path('register/', views.register, name='register'),
path('logout/', views.user_logout, name='logout'),
path('search/', views.search, name='search'),



path('cart/', views.cart, name='cart'),

path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),

path('cart/increase/<int:item_id>/', views.increase_quantity, name='increase_quantity'),

path('cart/decrease/<int:item_id>/', views.decrease_quantity, name='decrease_quantity'),

path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),


path('download-app/', views.download_app, name='download_app'),
path('supplier/', views.supplier, name='supplier'),
path('help/', views.help_page, name='help'),

]