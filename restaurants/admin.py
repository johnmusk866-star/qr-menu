from django.contrib import admin
from django.utils.html import format_html

from .models import Restaurant, Profile, Category, MenuItem


class CategoryInline(admin.TabularInline):
    model = Category
    extra = 0
    fields = ("name", "sort_order", "is_active")


class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 0
    fields = ("name", "category", "price", "is_available", "sort_order")


class ProfileInline(admin.TabularInline):
    model = Profile
    extra = 0
    fields = ("user", "phone", "is_active_owner")
    verbose_name = "Owner"


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "payment_status", "subscription_end", "owner_username", "logo_tag")
    list_filter = ("is_active", "payment_status")
    search_fields = ("name", "slug", "email", "address")
    prepopulated_fields = {"slug": ("name",)}
    inlines = [ProfileInline, CategoryInline]
    date_hierarchy = "created_at"

    @admin.display(description="Owner")
    def owner_username(self, obj):
        profile = obj.profiles.select_related("user").first()
        return profile.user.username if profile else "-"

    @admin.display(description="Logo")
    def logo_tag(self, obj):
        if obj.logo:
            return format_html('<img src="{}" style="height:32px;border-radius:4px"/>', obj.logo.url)
        return "-"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "restaurant", "is_active_owner", "created_at")
    list_filter = ("is_active_owner",)
    search_fields = ("user__username", "user__email", "restaurant__name")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "restaurant", "sort_order", "is_active")
    list_filter = ("is_active", "restaurant")
    search_fields = ("name", "restaurant__name")


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("name", "restaurant", "category", "price", "is_available", "image_tag")
    list_filter = ("is_available", "restaurant", "category")
    search_fields = ("name", "description", "restaurant__name")
    list_select_related = ("restaurant", "category")

    @admin.display(description="Image")
    def image_tag(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:32px;border-radius:4px"/>', obj.image.url)
        return "-"
