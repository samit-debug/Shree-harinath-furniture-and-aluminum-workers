from django.contrib import admin

from .models import ContactLead, Product, ProductCategory, Service, TeamContact


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "sort_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    list_editable = ("sort_order", "is_active")


class ProductInline(admin.TabularInline):
    model = Product
    extra = 0
    fields = ("name", "is_featured", "is_active", "sort_order")


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "sort_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}
    list_editable = ("sort_order", "is_active")
    inlines = [ProductInline]


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "is_featured", "is_active", "sort_order")
    list_filter = ("category", "is_featured", "is_active")
    search_fields = ("name", "description", "material", "use_area")
    list_editable = ("is_featured", "is_active", "sort_order")


@admin.register(TeamContact)
class TeamContactAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "phone", "sort_order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "role", "phone")
    list_editable = ("sort_order", "is_active")


@admin.register(ContactLead)
class ContactLeadAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "service_needed", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "phone", "service_needed", "message")
    list_editable = ("is_read",)
    readonly_fields = ("created_at",)
