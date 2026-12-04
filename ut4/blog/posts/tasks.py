from django.db.models import Avg, Sum
from django.db.models.functions import Length
from django_rq import job

import posts.models as pm


def send_message(to_user: str, msg: str) -> None:
    print(f'Sending {msg} to {to_user}...')


@job
def post_stats() -> None:

    stats = pm.Post.objects.aggregate(
        num_posts=Sum(1),
        avg_length=Avg(Length('content')),
    )
    print(f'Total Posts: {stats["num_posts"]}')
    print(f'Average Content Length: {stats["avg_length"]:.2f} characters')
