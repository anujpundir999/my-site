from django import forms
from .models import Comment


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["user_name", "user_email", "text"]
        labels = {
            "user_name": "Your Name",
            "user_email": "Your Email",
            "text": "Your Comment",
        }
        widgets = {
            "user_name": forms.TextInput(attrs={
                "placeholder": "Enter your full name",
                "class": "form-input"
            }),
            "user_email": forms.EmailInput(attrs={
                "placeholder": "your.email@example.com",
                "class": "form-input"
            }),
            "text": forms.Textarea(attrs={
                "placeholder": "Share your thoughts about this post...",
                "rows": 5,
                "class": "form-textarea"
            }),
        }