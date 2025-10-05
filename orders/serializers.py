from rest_framework import serializers
from .models import Order, LaundryItem, Service

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'

class LaundryItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaundryItem
        fields = '__all__'

class OrderSerializer(serializers.ModelSerializer):
    items = LaundryItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = '__all__'
