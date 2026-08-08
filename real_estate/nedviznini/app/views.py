from django.db.models import Model
from django.shortcuts import render, get_object_or_404, redirect

from app.forms import EstateForm
from app.models import Nedviznost, Agent


# Create your views here.
def index(request):
    estates = Nedviznost.objects.all()

    context = {'estates': estates}
    return render(request, 'index.html', context)


def estate_edit(request, estate_id):
    estate = get_object_or_404(Nedviznost, id=estate_id)

    if request.method == 'POST':
        form = EstateForm(request.POST, request.FILES, instance=estate)
        if form.is_valid():
            estate = form.save(commit=False)
            estate.save()
            form.save_m2m()
            estate.agent.add(Agent.objects.get(user=request.user))
            return redirect('index')

    form = EstateForm(instance=estate)
    context = {'form': form}
    return render(request, 'estate_edit.html', context)