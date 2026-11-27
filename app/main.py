import asyncio

from app.services.client import EvolutionWebSocketService

if __name__ == "__main__":
    asyncio.run(EvolutionWebSocketService().start())
