from django.db import models
from django.conf import settings


class Menu(models.Model):
    item_name = models.CharField(max_length=100)
    price = models.IntegerField()
    image = models.ImageField(upload_to='menu_images/', blank=True, null=True)

    def __str__(self):
        return self.item_name


class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    item = models.ForeignKey(Menu, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.customer_name} - {self.item.item_name}"


class Cart(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.CASCADE)
    session_key = models.CharField(max_length=40, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        if self.user:
            return f"Cart(user={self.user})"
        return f"Cart(session={self.session_key})"

    def total_price(self):
        return sum(ci.subtotal() for ci in self.items.all())


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    item = models.ForeignKey(Menu, on_delete=models.CASCADE)
    qty = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('cart', 'item')

    def __str__(self):
        return f"{self.qty} x {self.item.item_name}"

    def subtotal(self):
        return self.item.price * self.qty
