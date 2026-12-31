from django.contrib import admin

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = [
        "user",
        "ticket_type",
        "quantity",
        "unit_price",
        "status",
        "created_at",
    ]
    list_select_related = ["user", "ticket_type__event"]
    list_filter = ["status", "created_at"]
    search_fields = ["user__username", "ticket_type__event__title"]
