from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from users.services.create_user import create_user
from users.serializers.user_serializers import UserCreateSerializer

class CreateUserView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = UserCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = create_user(**serializer.validated_data)

        return Response({"id": user.id}, status=status.HTTP_201_CREATED)