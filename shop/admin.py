from django.contrib import admin

from shop.models import Item

admin.site.register(Item)

from shop.models import Sale

admin.site.register(Sale)
