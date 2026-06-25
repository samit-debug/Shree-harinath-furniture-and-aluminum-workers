from django.contrib.auth import views as auth_views
from django.urls import path
from . import views


app_name = 'website'

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('products/<int:product_id>/', views.product_detail, name='product_detail'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='website/login.html'),
        name='login',
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='website:home'),
        name='logout',
    ),
]
