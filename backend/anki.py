import requests
import json
from pathlib import Path
from .config import cfg
from .utils import logger

class AnkiConnector:
    def _invoke(self, action, **params):
        """Функция для отправки команд в AnkiConnect."""
        payload = {"action": action, "version": 6, "params": params}
        try:
            response = requests.post(cfg.ANKI_URL, json=payload).json()
            if len(response) != 2:
                raise Exception("Неверный ответ от Anki")
            if "error" in response and response["error"]:
                raise Exception(response["error"])
            return response["result"]
        except Exception as e:
            logger.error(f"Anki Connect Ошибка: {e}")
            return None

    def add_card(self, sentence: str, translation: str, media_path: Path):
        # Проверяем, существует ли файл перед отправкой
        if not media_path.exists():
            logger.error(f"Файл не найден: {media_path}")
            return False

        filename = media_path.name
        
        # 1. Сначала загружаем файл в медиа-папку Anki
        self._invoke("storeMediaFile", filename=filename, path=str(media_path.absolute()))

        # 2. Теперь создаем карточку, ссылаясь на этот файл
        note = {
            "deckName": cfg.DECK_NAME,
            "modelName": cfg.MODEL_NAME,
            "fields": {
                "English": sentence,
                "Russian": translation,
                "Media": f"[sound:{filename}]" 
            },
            "tags": ["tv-learning"]
        }
        return self._invoke("addNote", note=note)

        # 3. Отправляем в Anki
        result = self._invoke("addNote", note=note)
        
        if result:
            logger.info(f"Успех! Карточка создана (ID: {result})")
            return True
        else:
            logger.error("Не удалось создать карточку")
            return False