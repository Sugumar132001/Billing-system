from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_bill, name='create_bill'),
    path('summary/<int:pk>/', views.bill_summary, name='bill_summary'),
    path('purchases/', views.purchase_list, name='purchase_list'),
]
