from rest_framework.response import Response
from rest_framework.views import APIView

class Statusview(APIView):
    def get(self, request):
        res = {"mensaje": "OK"}
        return Response(res)