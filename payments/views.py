from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from subscriptions.models import Package
from .models import Gateway, Payment
from .serializers import GatewaySerializer


class GatewayView(APIView):
    def post(self, request):
        gateways = Gateway.objects.filter(is_enable=True)
        serializer = GatewaySerializer(gateways, many=True)
        return Response(serializer.data)


class PaymentView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        gateway_id = request.query_params.get('gateway')
        package_id = request.query_params.get('package')

        try:
            package = Package.objects.get(id=package_id, is_enable=True)
            gateway = Gateway.objects.get(id=gateway_id, is_enable=True)

        except (Package.DoesNotExist, Gateway.DoesNotExist):
            return Response(status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {'detail': 'No payment gateway is configured. A verified gateway integration is required before purchases can be completed.'},
            status=status.HTTP_503_SERVICE_UNAVAILABLE,
        )
