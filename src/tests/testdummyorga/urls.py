from django.http import HttpResponse
from pretix.multidomain import event_url


def testorga_view(request, **kwargs):
    return HttpResponse('ok')


event_patterns = [
    event_url(r'^testorga/$', testorga_view),
]
