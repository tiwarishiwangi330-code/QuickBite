from django.contrib import admin
from .models import Restaurant, Dish, Order, Feedback

class DishInline(admin.TabularInline):
    model = Dish
    extra = 20  # Shows 20 blank dish rows right when creating/editing a restaurant

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'rating', 'delivery_time')
    inlines = [DishInline]

@admin.register(Dish)
class DishAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'category', 'price')
    list_filter = ('restaurant', 'category')

admin.site.register(Order)
admin.site.register(Feedback)