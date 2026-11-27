from app.utils import secrets


class Processor:

    def __init__(self):
        self.filtered_items = secrets.FILTERED_ITENS

    def _extract_text(self, message):
        if message.get("conversation"):
            return message["conversation"]

        image_message = message.get("imageMessage") or {}
        caption = image_message.get("caption")
        if caption:
            return caption

        return None

    def get_filtered_message(self, group_id, data):
        key = data.get("key") or {}
        remote_jid = key.get("remoteJid")

        if remote_jid not in (group_id, f"{group_id}@g.us"):
            return None

        message = data.get("message") or {}
        text = self._extract_text(message)

        if text and self.filtered_items and self.filtered_items.casefold() in text.casefold():
            return text

        return None
