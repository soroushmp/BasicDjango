from django import forms

from main.models.comment import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'comment-input',
                'rows': 4,
                'placeholder': 'Share what you learned…',
                'maxlength': 2000,
            }),
        }