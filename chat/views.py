from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Message
from .serializers import MessageSerializer

# Create your views here.


class ChatHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        room = request.query_params.get("room", "global")
        messages = Message.objects.filter(room=room).order_by("timestamp")
        serializer = MessageSerializer(messages, many=True)
        return Response(serializer.data)