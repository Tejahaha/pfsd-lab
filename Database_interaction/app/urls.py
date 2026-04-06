from django.urls import path
from . import views
urlpatterns=[
    path('',views.shop,name='shop'),
    path('cart/',views.cart,name='cart'),
    path('add/<int:pk>/',views.add_to_cart,name='add'),
    path('remove/<int:pk>/',views.remove_from_cart,name='remove'),
    path('checkout/',views.checkout,name='checkout'),
]
