from django.contrib import admin
from django.template.defaultfilters import date
from django.utils.timezone import now

from .models import Agent, Feature, Nedviznost


# Register your models here.

class AgentAdmin(admin.ModelAdmin):
    list_display = ('name_surname',)

    def has_add_permission(self, request):
        return request.user.is_superuser


class FeatureAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')

    def has_add_permission(self, request):
        return request.user.is_superuser


class NedviznostAdmin(admin.ModelAdmin):
    list_display = ('name', 'area')
    exclude = ('agent',)

    def has_add_permission(self, request):
        return Agent.objects.filter(user=request.user).first()

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        curr_agent = Agent.objects.filter(user=request.user).first()

        if curr_agent:
            obj.agent.add(curr_agent)

    def delete_model(self, request, obj):
        if obj.features.exist():
            return
        super().delete_model(request, obj)

    def has_change_permission(self, request, obj=None):
        return Agent.objects.filter(user=request.user).first()

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            today = now().date()
            return qs.filter(date=today)



admin.site.register(Agent, AgentAdmin)
admin.site.register(Feature, FeatureAdmin)
admin.site.register(Nedviznost, NedviznostAdmin)


from django.contrib import admin
from .models import Pilot, Baloon, Airline, PilotAirline, Flight
# Register your models here.

class PilotAirlineInline(admin.TabularInline):
    model = PilotAirline
    extra = 0

class FlightAdmin(admin.ModelAdmin):
    list_display = ('code', 'take_off_airport', 'landing_airport', 'pilot')
    list_filter = ('airline', 'pilot')
    exclude = ('user',)
    search_fields = ('code', 'landing_airport', 'take_off_airport', 'pilot__name_surname')
    fieldsets = [
        (
            None,
            {
                "fields": ["code", "take_off_airport", "landing_airport", "image"],
            },
        ),
        (
            "Advanced info",
            {
                "fields": ["pilot", "airline", "baloon"],
            },
        ),
    ]
    def save_model(self, request, obj, form, change):
        obj.user = request.user
        return super().save_model(request, obj, form, change)

    def has_change_permission(self, request, obj=None):
        if obj and obj.user == request.user:
            return True
        return False

    def has_delete_permission(self, request, obj=None):
        return True

    def has_add_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True
        return False

class AirlineAdmin(admin.ModelAdmin):
    inlines = (PilotAirlineInline, )