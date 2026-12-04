from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render
from django.template.loader import render_to_string
from django.utils.translation import gettext as _
from markdown import markdown

from comments.forms import AddCommentForm

from .forms import AddPostForm
from .models import Post


@login_required
def post_list(request):
    posts = Post.objects.all()
    author = f'{request.user.first_name} {request.user.last_name}'
    return render(
        request,
        'posts/post/list.html',
        {
            'subtitle': 'Todos los posts',
            'posts': posts,
            'author': author,
        },
    )


@login_required
def post_detail(request, post: Post):
    comment_form = AddCommentForm()
    context = {'post': post, 'comment_form': comment_form}
    return render(request, 'posts/post/detail.html', context)


@login_required
def add_post(request):
    if request.method == 'POST':
        if (form := AddPostForm(request.POST, request.FILES)).is_valid():
            post = form.save()
            body = markdown(
                render_to_string(
                    'posts/emails/add.md',
                    {'post': post},
                )
            )
            email = EmailMessage(
                subject='New post',
                body=body,
                to=['super@blog.com'],
            )
            email.send()
            messages.success(request, _('Enhorabuena tines un nuevos post'))
            return redirect(post)
            # return redirect('posts:post-list')
    else:
        form = AddPostForm()
    return render(request, 'posts/post/add.html', {'form': form})


def add_comment(request, post: Post):
    if (form := AddCommentForm(request.POST)).is_valid():
        form.save(post, request.user)
    return redirect(post)


def delete_post(request, post: Post):
    post.delete()
    messages.success(request, 'Post eliminado')
    return redirect('posts:post-list')


def posts_by_category(request, post_category: str):
    posts = Post.objects.filter(category=post_category)
    return render(request, 'posts/post/list.html', {'posts': posts})
