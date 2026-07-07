from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_product),
    path('', views.get_products),
    path('update/<int:id>/', views.update_product),
    path('delete/<int:id>/', views.delete_product),
]