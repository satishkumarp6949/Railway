from django.contrib import admin
from django.urls import path
from foodapp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home & Other pages
    path('', views.home, name="home"),
    path('menu/', views.menu, name="menu"),
    path('order/<int:item_id>/', views.order, name="order"),
    path('success/', views.success, name="success"),
    path('track/', views.track_order, name="track"),

    # CART SYSTEM
    path('cart/', views.view_cart, name="cart"),
    path("cart/add/", views.add_to_cart, name="add_to_cart"),
    path('cart/remove/<int:item_id>/', views.remove_item, name="remove_item"),
    path('cart/update/<int:item_id>/', views.update_qty, name="update_qty"),

]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
