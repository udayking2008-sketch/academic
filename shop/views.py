from django.shortcuts import render,redirect
from .models import Item,Sale
from django.http import HttpResponse

def page1(request):
    if request.method == "POST":
        try:
            name = request.POST.get('name')
            price = request.POST.get('price')
            stock = request.POST.get('stock')

            Item.objects.create(
                name=name,
                price=price,
                stock=stock
            )

            return redirect('page1')   

        except Exception as e:
            print(e)

    products = Item.objects.all()

    return render(request, 'page1.html', {
        'products': products
    })


def page2(request):
    products = Item.objects.all()
    items = Sale.objects.all()

    if request.method == "POST":
        try:
            item_id = request.POST.get('item')
            quantity = int(request.POST.get('quantity'))

            item = Item.objects.get(id=item_id)

            if quantity > item.stock:
                return render(request, 'page2.html', {
                    'products': products,
                    'items': items,
                    'error': 'Insufficient stock!'
                })

            balance = item.stock - quantity

            Sale.objects.create(
                item=item,
                quantity=quantity,
                balance=balance
            )

            item.stock = balance
            item.save()

            return redirect('sale')

        except Exception as e:
            print(e)

    return render(request, 'page2.html', {
        'products': products,
        'items': items
    })