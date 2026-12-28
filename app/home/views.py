from django.shortcuts import render, get_object_or_404, redirect

from .models import Description
from .forms import DescriptionForm


# Home page
def home(request):

    descriptions = Description.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'descriptions': descriptions
    })


# Description detail page
def description_detail(request, id):

    description = get_object_or_404(Description, id=id)

    return render(request, 'description_detail.html', {
        'description': description
    })


# Add description
def add_description(request):

    if request.method == 'POST':

        form = DescriptionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('home:home')

    else:
        form = DescriptionForm()

    return render(request, 'add_description.html', {
        'form': form
    })
