from django.shortcuts import render, get_object_or_404, redirect
from .models import Table, Category, MenuItem, Order, OrderItem, RoomRequest
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import RoomRequestItem
from django.http import HttpResponse

def menu_view(request, table_id):
    table = get_object_or_404(Table, id=table_id)
    categories = Category.objects.all()
    items = MenuItem.objects.all()
    room_request_items = RoomRequestItem.objects.all()
    print(f"🔍 Looking for Table ID: {table_id}")

    if request.method == 'POST':
        if 'submit_order' in request.POST:
            order = Order.objects.create(table=table)
            for item in items:
                qty = int(request.POST.get(f'item_{item.id}', 0))
                if qty > 0:
                    OrderItem.objects.create(order=order, menu_item=item, quantity=qty)
            table.is_occupied = True
            table.save()
            return redirect('menu', table_id=table.id)

        elif 'room_request' in request.POST:
            item_id = request.POST.get('request_type')
            try:
                item = RoomRequestItem.objects.get(id=item_id)
                RoomRequest.objects.create(table=table, request_type=item)
            except RoomRequestItem.DoesNotExist:
                pass
            return redirect('menu', table_id=table.id)
        

    return render(request, 'menu.html', {
        'table': table,
        'categories': categories,
        'items': items,
        'room_request_items': room_request_items,
    })


@csrf_exempt
def staff_dashboard(request):
    if request.method == 'POST':
        order_id = request.POST.get('order_id')
        try:
            order = Order.objects.get(id=order_id)
            order.is_completed = True
            order.save()
            return JsonResponse({'status': 'ok'})
        except Order.DoesNotExist:
            return JsonResponse({'status': 'error'}, status=404)

    orders = Order.objects.filter(is_completed=False).order_by('-created_at')
    requests = RoomRequest.objects.filter(is_resolved=False).order_by('-requested_at')
    return render(request, 'staff_dashboard.html', {
        'orders': orders,
        'requests': requests
    })
