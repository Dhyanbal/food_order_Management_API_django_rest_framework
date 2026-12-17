from rest_framework import serializers
from django.utils import timezone
from .models import FoodOrder
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    class Meta:
        model = User
        fields = ['username', 'email', 'password']
    def create(self, validated_data):
        user = User.objects.create_user(username=validated_data['username'], email=validated_data['email'], password=validated_data['password'])
        return user

class FoodOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodOrder
        fields = '__all__'
    def validate_customer_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Customer name cannot be empty.")
        return value.strip()
    def validate_food_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Food name cannot be empty.")
        return value.strip()
    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than zero.")
        return value
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value
    def validate_delivery_address(self, value):
        if not value.strip():
            raise serializers.ValidationError("Delivery address cannot be empty.")
        return value.strip()
    def validate_status(self, value):
        valid_status = ['pending', 'confirmed', 'preparing', 'delivered', 'canceled']
        if value not in valid_status:
            raise serializers.ValidationError("Invalid status.")
        return value
    def validate_order_date(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError("Order date cannot be in the past.")
        return value