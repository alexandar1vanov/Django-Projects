from django.contrib import admin
from django.db.models import Count

from torta_app.models import Cake, Baker


# Register your models here.
class BakerAdmin(admin.ModelAdmin):
    list_display = ("name", "email")

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs.annotate(cake_count=Count('cakes')).filter(cake_count__lt=5)
        return qs


class CakeAdmin(admin.ModelAdmin):
    list_display = ("name", "price")

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return obj and obj.baker.user == request.user

    def save_model(self, request, obj, form, change):
        baker = Baker.objects.filter(user=request.user).first()
        bakers_cakes = Cake.objects.filter(baker=baker).all()

        if not change and bakers_cakes.count() > 10:
            return

        total = 0
        for cake in bakers_cakes:
            total += cake.price

        if total >= 10000:
            return

        if Cake.objects.filter(name=obj.name).exists():
            return

        super().save_model(request, obj, form, change)


admin.site.register(Cake, CakeAdmin)
admin.site.register(Baker, BakerAdmin)
