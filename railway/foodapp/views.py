from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Menu, Order, Cart, CartItem


# ------------------------------
# HOME PAGE
# ------------------------------
def home(request):
    return render(request, "home.html")


# ------------------------------
# MENU PAGE
# ------------------------------
def menu(request):
    items = Menu.objects.all()
    return render(request, "menu.html", {"items": items})


# ------------------------------
# ORDER PAGE (Buy Now)
# ------------------------------
def order(request, item_id):
    item = get_object_or_404(Menu, id=item_id)

    if request.method == "POST":
        name = request.POST['name']
        phone = request.POST['phone']
        Order.objects.create(customer_name=name, phone=phone, item=item)
        return redirect("success")

    return render(request, "order.html", {"item": item})


# ------------------------------
# SUCCESS PAGE
# ------------------------------
def success(request):
    return render(request, "success.html")


# ------------------------------
# TRACK ORDER
# ------------------------------
def track_order(request):
    orders = None

    if request.method == "POST":
        phone = request.POST['phone']
        orders = Order.objects.filter(phone=phone)

    return render(request, "track.html", {"orders": orders})


# ==================================================
#                CART SYSTEM
# ==================================================

def get_cart(request):
    """Get or create a cart for the current session."""
    if not request.session.session_key:
        request.session.create()
    cart, created = Cart.objects.get_or_create(session_key=request.session.session_key)
    return cart


# ------------------------------
# ADD TO CART  (AJAX)
# ------------------------------
@csrf_exempt  # Remove if sending CSRF token from JS
def add_to_cart(request):
    if request.method == "POST":
        data = json.loads(request.body)
        item_id = data.get("item_id")
        qty = int(data.get("qty", 1))

        cart = get_cart(request)
        item = get_object_or_404(Menu, id=item_id)

        cart_item, created = CartItem.objects.get_or_create(cart=cart, item=item)

        if not created:
            cart_item.qty += qty
        else:
            cart_item.qty = qty

        cart_item.save()

        return JsonResponse({"status": "success", "qty": cart_item.qty})
    return JsonResponse({"status": "fail"}, status=400)


# ------------------------------
# VIEW CART
# ------------------------------
def view_cart(request):
    cart = get_cart(request)
    items = cart.items.all()
    total = cart.total_price()  # Make sure you have this method in Cart model

    return render(request, "cart.html", {
        "cart": cart,
        "items": items,
        "total": total
    })


# ------------------------------
# REMOVE ITEM (AJAX)
# ------------------------------
@csrf_exempt
def remove_item(request, item_id):
    cart = get_cart(request)
    CartItem.objects.filter(cart=cart, item_id=item_id).delete()
    return redirect("cart")



# ------------------------------
# UPDATE QUANTITY (AJAX)
# ------------------------------
@csrf_exempt
def update_qty(request, item_id):
    if request.method == "POST":
        action = request.POST.get("action")  # increase / decrease

        cart = get_cart(request)
        cart_item = get_object_or_404(CartItem, cart=cart, item_id=item_id)

        if action == "increase":
            cart_item.qty += 1
        elif action == "decrease" and cart_item.qty > 1:
            cart_item.qty -= 1

        cart_item.save()

        return redirect("cart")

    return redirect("cart")



