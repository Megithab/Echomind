from django import forms
from .models import Post, Comment

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['category','title','body','image','emotion_tag','intensity','temperature','gender','emotion_text']
        widgets = {
            'body': forms.Textarea(attrs={
                'placeholder': "What’s weighing on your heart right now? You’re safe here.",
                'rows': 4,
                'cols': 40
            }),
            'title': forms.TextInput(attrs={
                'placeholder': "Give it a gentle title (optional)"
            })
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']