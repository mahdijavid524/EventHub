from django.contrib import admin

from .models import Event, TicketType


class TicketTypeInline(admin.TabularInline):
    model = TicketType
    extra = 1


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ["title", "city", "starts_at", "is_published"]
    list_filter = ["is_published", "city"]
    search_fields = ["title", "description"]
    inlines = [TicketTypeInline]


@admin.register(TicketType)
class TicketTypeAdmin(admin.ModelAdmin):
    list_display = ["event", "name", "price", "capacity", "sales_end_at"]
    search_fields = ["name"]
