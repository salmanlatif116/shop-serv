from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.views import APIView



class Testing(APIView):
    def get(self, request):
        return JsonResponse({"message": "Hi i am user Salman"})