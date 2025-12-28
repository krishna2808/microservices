from rest_framework.views import APIView
from rest_framework.response import Response
from .models import User

class CreateUser(APIView):
    def post(self, request):
        user = User.objects.create(
            name=request.data["name"],
            email=request.data["email"]
        )
        return Response({
            "id": user.id,
            "name": user.name,
            "email": user.email
        })

class GetUser(APIView):
    def get(self, request, user_id):
        user = User.objects.get(id=user_id)
        return Response({
            "id": user.id,
            "name": user.name,
            "email": user.email
        })
