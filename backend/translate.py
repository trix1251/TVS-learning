from deep_translator import GoogleTranslator
from .config import cfg
from .utils import logger

class TranslatorService:
    def __init__(self):
        # Настраиваем переводчик (из en в ru)
        self.translator = GoogleTranslator(source=cfg.SOURCE_LANG, target=cfg.TARGET_LANG)

    def translate(self, text: str) -> str:
        try:
            # Магия перевода
            res = self.translator.translate(text)
            logger.info(f"Перевод: '{text}' -> '{res}'")
            return res
        except Exception as e:
            logger.error(f"Ошибка перевода: {e}")
            return "[Ошибка перевода]"