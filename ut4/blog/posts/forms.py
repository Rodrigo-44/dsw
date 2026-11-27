from django import forms
from django.utils.text import slugify

from .models import Post


class AddPostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'content', 'cover')

    def save(self, *args, **kwargs):
        post = super().save(commit=False)
        post.slug = slugify(post.title)
        post = super().save(*args, **kwargs)
        return post

    def clean_title(self):
        if (title := self.cleaned_data.get('title')).isupper():
            raise forms.ValidationError('Title cannot be all uppercase.')
        return title
