from rest_framework.views import APIView
from rest_framework.response import Response
from .services import create_order

class CreateOrder(APIView):
    def post(self, request):
        order = create_order(
            request.data["user_id"],
            request.data["amount"]
        )
        return Response({
            "order_id": order.id,
            "status": order.status
        })
