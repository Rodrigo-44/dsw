from django.shortcuts import render


def custom_404(request, exception):
    context = {}
    return render(request, '404.html', context, status=404)
