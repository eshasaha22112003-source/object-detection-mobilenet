from django.shortcuts import render
from .models import TrackingData

# homepage
def home(request):
    return render(request, 'home.html')


# show tracking records
def tracking_list(request):
    data = TrackingData.objects.all().order_by('-timestamp')
    return render(request, 'tracking_list.html', {'data': data})


# save data (image + location)
def add_tracking(request):
    if request.method == "POST":
        image = request.FILES.get('image')
        latitude = request.POST.get('latitude')
        longitude = request.POST.get('longitude')

        TrackingData.objects.create(
            image=image,
            latitude=latitude,
            longitude=longitude
        )

    return render(request, 'add_tracking.html')

