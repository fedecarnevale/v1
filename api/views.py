from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser

class PrivateData(APIView):
    permission_classes = [IsAdminUser]
    def get(self, request):
        return Response({"secret": "Admin only"})