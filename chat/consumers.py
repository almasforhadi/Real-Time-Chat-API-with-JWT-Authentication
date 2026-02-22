import json
from urllib.parse import parse_qs
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async


class ChatConsumer(AsyncWebsocketConsumer):

    async def connect(self):
        # Lazy imports (IMPORTANT)
        from rest_framework_simplejwt.tokens import AccessToken
        from django.contrib.auth.models import User
        try:
            query_params = parse_qs(self.scope["query_string"].decode())
            token = query_params.get("token", [None])[0]
            self.room_name = query_params.get("room", ["global"])[0]
            self.room_group_name = f"chat_{self.room_name}"

            if not token:
                await self.close()
                return

            access_token = AccessToken(token)
            user_id = access_token["user_id"]
            self.user = await sync_to_async(User.objects.get)(id=user_id)

        except Exception:
            await self.close()
            return

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name,
        )

        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name,
        )

    async def receive(self, text_data):
        from .models import Message
        
        data = json.loads(text_data)
        message = data.get("message")

        if not message:
            return

        await sync_to_async(Message.objects.create)(
            user=self.user,
            room=self.room_name,
            content=message,
        )

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type": "chat_message",
                "username": self.user.username,
                "message": message,
            },
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))