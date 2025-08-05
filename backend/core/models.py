from django.db import models
from django.core.files.base import ContentFile
import qrcode
import io

# 🍽️ Table or Room (for restaurant or lodge)
class Table(models.Model):
    name = models.CharField(max_length=100)
    is_occupied = models.BooleanField(default=False)
    qr_code = models.ImageField(upload_to='qrcodes/', blank=True, null=True)

    def __str__(self):
        return self.name

    def generate_qr_code(self):
        url = f"http://localhost:8000/table/{self.id}/menu/"
        qr = qrcode.make(url)
        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")
        filename = f"table-{self.id}-qr.png"
        self.qr_code.save(filename, ContentFile(buffer.getvalue()), save=False)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.generate_qr_code()
        super().save(update_fields=['qr_code'])  # Save QR after ID is available

# 🗂️ Category (Food, Drink, Service)
class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

# 📋 Menu Item
class MenuItem(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

# 📦 Order
class Order(models.Model):
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_completed = models.BooleanField(default=False)

    def __str__(self):
        return f"Order #{self.id} - {self.table.name}"

# ➕ Order Items (many-to-many with quantity)
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.menu_item.name}"

class RoomRequestItem(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

# 🧴 Room Service / Extra Requests
class RoomRequest(models.Model):
    table = models.ForeignKey(Table, on_delete=models.CASCADE)
    request_type = models.ForeignKey(RoomRequestItem, on_delete=models.CASCADE)
    is_resolved = models.BooleanField(default=False)
    requested_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.table.name} - {self.request_type.name}"


