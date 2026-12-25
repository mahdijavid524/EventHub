from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "ok"})


def about(request):
    return JsonResponse({"name": "EventHub", "version": "0.1.0"})
