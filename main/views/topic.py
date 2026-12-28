from django.shortcuts import render

from main.models import Topic


def topic_detail(request, pk):
    topic = Topic.objects.get(pk=pk)

    return render(request, 'topic.html', {'topic': topic})
