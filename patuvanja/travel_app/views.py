from django.shortcuts import render, redirect
from django.template import context

from travel_app.forms import TravelForm
from travel_app.models import Travel, TourGuide


# Create your views here.
def index(request):
    travels = Travel.objects.all()

    context = {'travels': travels}
    return render(request, 'index.html', context)

def add(request):
    if request.method == 'POST':
        form = TravelForm(request.POST, request.FILES)
        if form.is_valid():
            travel = form.save(commit=False)
            travel.tour_guide = TourGuide.objects.filter(user = request.user).first()
            travel.save()
            return redirect('index')
    form = TravelForm()

    context = {"form": form}
    return render(request, 'add.html', context)