from django.db import models

from main.models.logged import Logged


class Topic(Logged):
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='topics')


    def __str__(self):
        return f'{self.category} - {self.title}'