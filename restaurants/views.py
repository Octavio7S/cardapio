from django.shortcuts import render
from .forms import RestaurantForm


def restaurant_dashboard(request, restaurant_slug):
    return render(request, 'restaurant/restaurant_dashboard.html', {
        'restaurant_slug': restaurant_slug,
    })


def restaurant_create(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST, request.FILES)
        if form.is_valid():
            restaurant = form.save()
            return redirect('restaurant_dashboard', restaurant_slug=restaurant.slug)
    else:
        form = RestaurantForm()

    return render(request, 'restaurant/restaurant_form.html', {
        'form': form,
    })
