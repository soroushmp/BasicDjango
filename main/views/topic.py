from django.shortcuts import get_object_or_404, render

from main.models import Topic


def topic_detail(request, pk):
    topic = get_object_or_404(Topic.objects.select_related('category'), pk=pk)

    return render(request, 'topic.html', {'topic': topic})
