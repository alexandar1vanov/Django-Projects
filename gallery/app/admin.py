from datetime import timezone

from django.contrib import admin
from django.utils.timezone import now

from app.models import Artist, Exhibition, Artwork


# Register your models here.
class ArtistAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        return request.user.is_superuser

class ExhibitionAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        return request.user.is_superuser

    def get_queryset(self, request):
        querySet = super().get_queryset(request)

        if request.user.is_superuser:
            return querySet.filter(date_end__gt=now())

        artist = Artist.objects.filter(user = request.user).first()

        if not artist:
            return querySet.none()

        return querySet.filter(artworks__artist = artist)


class ArtworkAdmin(admin.ModelAdmin):
    exclude = ('artist',)

    def has_add_permission(self, request):
        return Artist.objects.filter(user=request.user).exists()

    def save_model(self, request, obj, form, change):
        artist = Artist.objects.get(user=request.user)
        obj.artist = artist
        super().save_model(request, obj, form, change)

    def has_change_permission(self, request, obj=None):
        return Artist.objects.filter(user=request.user).exists()



admin.site.register(Artist, ArtistAdmin)
admin.site.register(Exhibition, ExhibitionAdmin)
admin.site.register(Artwork, ArtworkAdmin)