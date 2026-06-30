from django.shortcuts import render

from django.shortcuts import render
from .models import Form


def index(request):
    images = Form.objects.all()
    return render(request, 'dashboard/index.html', {'images': images})

