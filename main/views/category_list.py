from django.shortcuts import render

from main.models import Category


def category_list(request):
    categories = Category.objects.order_by('name', 'pk')
    return render(request, 'category_list.html', {'category_list': categories})
