from django.urls import path
from . import views 
# Import views from the same app folder

urlpatterns = [
    path('', views.home, name='home'),  # Home page
    path('login/',views.login, name='login'), # Login
    path('register/', views.register, name='register'), # Register
    path('logout/', views.logout, name='logout'), # Logout 
    path('categories/', views.categories_view, name='categories'),# Categories list
    path('categories/add/', views.add_category_view, name='add_category'),# Add Category
    path('categories/edit/<int:category_id>/', views.edit_category_view, name='edit_category'),# Edit Category
    path('categories/delete/<int:category_id>/', views.delete_category_view, name='delete_category'),# Delete Category
    path('categories/<int:category_id>/', views.category_products_view, name='category_products'),# Products in Category
    path('products/', views.all_products_view, name='all_products'),# All Products
    path('categories/<int:category_id>/products/', views.category_products_view, name='category_products'),# Products in Category
    path('categories/<int:category_id>/products/add/', views.add_product_view, name='add_product'),# Add Product to Category
    path('product/<int:product_id>/', views.product_detail_view, name='product_detail'),# Product Detail
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),# Add to Cart
    path('cart/', views.cart_view, name='cart_view'),# View Cart
    path('cart/increase/<int:cart_item_id>/', views.increase_quantity, name='increase'),# Increase Cart Item Quantity
    path('cart/decrease/<int:cart_item_id>/', views.decrease_quantity, name='decrease'),# Decrease Cart Item Quantity
    path('check_out/',views.place_order,name='check_out'),
    path('order/success/<int:order_id>/', views.order_success, name='order_success'),# Order Success Page
    path('order/history/', views.order_history, name='order_history'),# Order History Page
    path('admin_order/history/', views.admin_order_history, name='admin_order_history'),# Admin Order History Page
    path('update_order_status/<int:order_id>/', views.update_order_status, name='update_order_status'),# Order Update Page
    path('add_feedback/<int:order_id>/', views.add_feedback, name='add_feedback'),# Add Feedback Page
    path('feedback/', views.feedback_list, name='feedback'),# Feedback List Page
    path('mens_watches/', views.mens_watches, name='mens_watches'),# Men's Watches      
    path('womens_watches/', views.womens_watches, name='womens_watches'),# Women's Watches
    path('admin_users/', views.user_views, name='user_views'),
    path('admin_users/<int:user_id>/orders/', views.user_order_history, name='user_order_history'),
    path('monthly_report/', views.monthly_report, name='monthly_report'),# Monthly Report Page

]