import time
from django.http import JsonResponse

def sleep(request):
    time.sleep(0.1)  
    return JsonResponse({"msg": "done"})
