from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('services/', views.services, name='services'),
    path('menu/<int:rest_id>/', views.restaurant_menu, name='menu'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/update/<int:dish_id>/<str:action>/', views.update_cart, name='update_cart'),
    path('payment/', views.payment_view, name='payment'),
    path('invoice/<int:order_id>/', views.invoice_view, name='invoice'),
    path('feedback/', views.feedback_view, name='feedback'),
]