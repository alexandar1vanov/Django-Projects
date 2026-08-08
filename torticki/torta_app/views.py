from django.shortcuts import render, get_object_or_404, redirect

from torta_app.forms import TortaForm
from torta_app.models import Cake, Baker


# Create your views here.

def index(request):
    cakes = Cake.objects.all()

    context = {'cakes': cakes}
    return render(request, 'index.html', context)


def add(request):
    if request.method == 'POST':
        form = TortaForm(request.POST, request.FILES)
        if form.is_valid():
            cake = form.save(commit=False)
            cake.baker = Baker.objects.filter(user=request.user).first()
            cake.save()
            return redirect('index')
    form = TortaForm()

    context = {'form': form}

    return render(request, 'add.html', context)
