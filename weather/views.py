from django.shortcuts import render  # type: ignore[import]  # noqa: I001

# Create your views here.
def index(request):
    return render(request, 'weather/weather.html')

