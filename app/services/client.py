import asyncio
import json

import socketio

from app.utils import secrets
from app.utils.processing import Processor
from .evolution import EvolutionAPIService


def _json_default(obj):
    if isinstance(obj, bytes):
        return obj.hex()
    return str(obj)


class EvolutionWebSocketService:

    def __init__(self):
        self.url = secrets.EVOLUTION_URL
        self.api_key = secrets.EVOLUTION_API_KEY
        self.instance_name = secrets.EVOLUTION_INSTANCE_NAME
        self.promotion_group = secrets.EVOLUTION_PROMOTION_GROUP

        self.namespace = f"/{self.instance_name}"
        self.processor = Processor()
        self.evolution_api = EvolutionAPIService()
        self.sio = socketio.AsyncClient(reconnection=True)
        self._register_handlers()

    def _register_handlers(self):
        self.sio.on("connect", self._on_connect, namespace=self.namespace)
        self.sio.on("connect_error", self._on_connect_error, namespace=self.namespace)
        self.sio.on("disconnect", self._on_disconnect, namespace=self.namespace)
        self.sio.on(
            "messages.upsert", self._on_message_upsert, namespace=self.namespace
        )

    async def _on_connect(self):
        print(f"Conectado com sucesso à instância '{self.instance_name}'!")

    async def _on_connect_error(self, data):
        print("Erro de conexão:", data)

    async def _on_disconnect(self):
        print("Desconectado do servidor.")

    async def _on_message_upsert(self, payload):
        data = payload.get("data", {})
        if data.get("status") != "DELIVERY_ACK":
            return

        print("[DELIVERY_ACK]:")
        print(json.dumps(data, indent=2, ensure_ascii=False, default=_json_default))

        message = self.processor.get_filtered_message(self.promotion_group, data)
        if message:
            self.evolution_api.send_message_to_group(message)

    async def start(self):
        try:
            await self.sio.connect(
                f"{self.url}?apikey={self.api_key}",
                namespaces=[self.namespace],
                transports=["websocket"],
            )
            await self.sio.wait()
        except Exception as e:
            print(f"Falha ao iniciar conexão: {e}")
        finally:
            await self.sio.disconnect()


if __name__ == "__main__":
    asyncio.run(EvolutionWebSocketService().start())
