from django.contrib.auth.models import User
from django.db import models

from main.models import Topic
from main.models.logged import Logged


class Comment(Logged):
    text = models.TextField()
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name='comments')

    def __str__(self):
        return f'{self.user.username} - {self.topic}'