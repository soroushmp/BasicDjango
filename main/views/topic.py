from django.shortcuts import get_object_or_404, render

from main.models import Topic
from main.models.comment import Comment


def topic_detail(request, pk):
    topic = get_object_or_404(Topic.objects.select_related('category'), pk=pk)
    if request.method == 'POST' and request.user.is_authenticated:
        comment_text = request.POST.get('text', '').strip()
        if comment_text:
            Comment.objects.create(text=comment_text, user=request.user, topic=topic)
    return render(request, 'topic.html', {'topic': topic})