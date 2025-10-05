from rest_framework import viewsets
from .models import Order, LaundryItem, Service
from .serializers import OrderSerializer, LaundryItemSerializer, ServiceSerializer

class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer

class LaundryItemViewSet(viewsets.ModelViewSet):
    queryset = LaundryItem.objects.all()
    serializer_class = LaundryItemSerializer

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
