from django.contrib import admin
from .models import todo,Product ,ProductCertificates,ProductReview,ProductStore


# Register your models here.
admin.site.register(todo)

#Configuring the admin panel for product model for relationships tables

# admin.site.register(Product)
class ProductReviewInline(admin.TabularInline):
    model = ProductReview
    extra =2

class ProductAdmin(admin.ModelAdmin):
    list_display=('name','price')
    inlines=[ProductReviewInline]

class ProductStoreAdmin(admin.ModelAdmin):
    list_display=('storeName','location')
    filter_horizontal=('product',)

class ProductCertificateAdmin(admin.ModelAdmin):
    list_display=('certificateNumber','issuedBy','issuedDate','validUntil')


admin.site.register(Product,ProductAdmin)
admin.site.register(ProductStore,ProductStoreAdmin)
admin.site.register(ProductCertificates,ProductCertificateAdmin)



