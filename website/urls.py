from django.urls import path
from . import views


app_name = 'website'

urlpatterns = [
    path('login/', views.customer_login, name='customer_login'),
    path('register/', views.customer_register, name='customer_register'),
    path('logout/', views.customer_logout, name='customer_logout'),
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('owner-login/', views.owner_login, name='owner_login'),
    path('owner-logout/', views.owner_logout, name='owner_logout'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
]
