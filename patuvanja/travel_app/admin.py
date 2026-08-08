from django.contrib import admin
from django.db.models import Count

from travel_app.models import TourGuide, Travel


# Register your models here.
class TourGuideAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser

#     На супер-корисниците во Админ панелот им се прикажуваат само туристичките водачи со помалку од 3 дестинации
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs.annotate(travel_count = Count("travel")).filter(travel_count__lt=3)

        
class TravelAdmin(admin.ModelAdmin):
    list_display = ('place',)
    search_fields = ('place',)

    exclude = ['tour_guide']

    def has_change_permission(self, request, obj=None):
        if obj is None:
            return True
        try:
            return obj.tour_guide.user == request.user
        except Travel.tour_guide.RelatedObjectDoesNotExist:
            return False

    # Туристички водач не може да додаде дестинација, ако веќе постои дестинација со тоа име
    def save_model(self, request, obj, form, change):
        tour_guide = TourGuide.objects.filter(user=request.user).first()
        travels = Travel.objects.filter(tour_guide=tour_guide).all()

        total_sum = 0
        for travel in travels:
            total_sum += travel.price

        if len(travels) > 5:
            return

        if total_sum + obj.price > 50000:
            return

        if Travel.objects.filter(place = obj.place).exists():
            return

        obj.tour_guide = tour_guide

        super().save_model(request, obj, form, change)



admin.site.register(TourGuide, TourGuideAdmin)
admin.site.register(Travel, TravelAdmin)
