
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from .views import (
    RegisterView,
    FoodOrderListView,
    FoodOrderDetailView
)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', obtain_auth_token, name='login'),
    path('orders/', FoodOrderListView.as_view(), name='order-list'),
    path('orders/<int:pk>/', FoodOrderDetailView.as_view(), name='order-detail'),

]
