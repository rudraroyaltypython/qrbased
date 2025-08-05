from django.contrib import admin
from .models import Table, Category, MenuItem, Order, OrderItem, RoomRequest
from .models import RoomRequestItem

admin.site.register(RoomRequestItem)
admin.site.register(Table)
admin.site.register(Category)
admin.site.register(MenuItem)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(RoomRequest)
