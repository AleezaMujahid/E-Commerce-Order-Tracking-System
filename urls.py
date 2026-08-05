from django.urls import path 
from . import views 

app_name = 'shop'

urlpatterns = [
    path('products/', views.ProductListView.as_view(), name='product-list'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail' ),

    path('orders/', views.OrderListView.as_view(), name='order-list'),
    path('orders/<int:pk>/', views.OrderDetailView.as_view(), name='order-detail'),

    path('track/<uuid:order_number>/', views.OrderTrackingView.as_view(), name='order-tracking'),
] 
