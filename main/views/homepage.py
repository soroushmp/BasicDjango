from django.contrib.auth.models import User
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render


def homepage(request: HttpRequest) -> HttpResponse:
    page_data = {
        'message': f'Hello {request.user.username if request.user.is_authenticated else 'Anonymous User'}!',
    }

    if request.user.is_superuser:
        page_data['users_list'] = User.objects.all()

    return render(request, 'index.html', context={'page_data': page_data})
