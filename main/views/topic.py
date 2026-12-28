from django.shortcuts import get_object_or_404, redirect, render

from main.forms.comment import CommentForm
from main.models import Topic
from main.models.comment import Comment


def topic_detail(request, pk):
    topic = get_object_or_404(Topic.objects.select_related('category'), pk=pk)
    form = None
    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            form.instance.user = request.user
            form.instance.topic = topic
            form.save()
            # Comment.objects.create(text=form.cleaned_data['text'], user=request.user, topic=topic)
            return redirect('topic', pk=topic.pk)  # PRG: no double-post on refresh
    elif request.user.is_authenticated:
        form = CommentForm()
    return render(request, 'topic.html', {'topic': topic, 'form': form})