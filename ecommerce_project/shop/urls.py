from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView


urlpatterns = [
    path('', views.ProductListView.as_view(), name='product-list'),
    path('product/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('product/add/', views.ProductCreateView.as_view(), name='product-add'),
    path('product/<int:pk>/edit/', views.ProductUpdateView.as_view(), name='product-edit'),
    path('product/<int:pk>/delete/', views.ProductDeleteView.as_view(), name='product-delete'),
    
    # Cart
    path('cart/', views.view_cart, name='cart'),
    path('cart/add/<int:pk>/', views.add_to_cart, name='cart-add'),
    path('cart/remove/<int:pk>/', views.remove_from_cart, name='cart-remove'),

    # Auth
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),

    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),

   

]
