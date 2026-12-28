from django.shortcuts import render

from main.models import Category


def category_detail(request, pk):
    category = Category.objects.get(pk=pk)
    topic_list = category.topics.all()

    return render(request, 'category.html', {'category': category, 'topic_list': topic_list})
