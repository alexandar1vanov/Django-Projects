from django.shortcuts import render, redirect

from app.forms import ArtForm
from app.models import Exhibition, Artwork, Artist


# Create your views here.
def index(request):
    artist = Artist.objects.filter(user=request.user).first()

    exhibitions = Exhibition.objects.filter(artworks__artist=artist)
    artworks = Artwork.objects.all()

    context = {'exhibitions': exhibitions, 'artworks': artworks}

    return render(request, 'index.html', context)


def add(request):
    if request.method == 'POST':
        form = ArtForm(request.POST, request.FILES)
        if form.is_valid():
            art = form.save(commit=False)
            art.artist = Artist.objects.get(user=request.user)
            art.save()
            return redirect('index')
    form = ArtForm()

    context = {'form': form}

    return render(request, 'add.html', context)
