from django.shortcuts import render
from django.views.generic import ListView, DetailView 
from.models import Product , Order
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.
class ProductListView(ListView):
    model = Product 
    template_name = 'shop/product_list.html'
    context_object_name = 'products' 

class ProductDetailView(DetailView):
    model = Product 
    template_name = 'shop/product_detail.html'
    #context_object_name = 'product' 

class OrderListView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'shop/orders_list.html'
    context_object_name = 'orders'

    def get_queryset (self):
        return Order.objects.filter(customer=self.request.user).order_by('-created_at') 

class OrderDetailView(LoginRequiredMixin, DetailView):
    model = Order 
    template_name= 'shop/order_detail.html'

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user)

class OrderTrackingView(DetailView):
    model = Order
    template_name = 'shop/order_tracking.html'
    slug_field = 'order_number'
    slug_url_kwarg = 'order_number' 


    
