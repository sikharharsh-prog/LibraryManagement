from django.http import JsonResponse

def home(request):
    return JsonResponse({"message": "Library API is running"}, safe=False)
