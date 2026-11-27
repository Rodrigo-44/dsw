from posts.models import Post


def last_post(request) -> dict:
    if post := Post.objects.last():
        return {'last_post': post}
    return {}
