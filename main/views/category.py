from django.shortcuts import get_object_or_404, render

from main.models import Category


def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    topic_list = category.topics.order_by('title', 'pk')

    return render(request, 'category.html', {'category': category, 'topic_list': topic_list})
