import sys
from pathlib import Path
from .utils import logger, clean_subtitle_text
from .media import MediaExtractor
from .translate import TranslatorService
from .anki import AnkiConnector

class Processor:
    def __init__(self):
        self.media = MediaExtractor()
        self.translator = TranslatorService()
        self.anki = AnkiConnector()

    def process(self, video_path: str, sub_text: str, start: float, end: float):
        # 1. Чистим текст
        text = clean_subtitle_text(sub_text)
        if not text:
            logger.warning("Пустой текст, пропускаем.")
            return

        logger.info(f"Обработка фразы: {text}")

        # 2. Придумываем имя файлу (название видео + время)
        safe_name = Path(video_path).stem.replace(" ", "_")
        timestamp = int(start)
        filename = f"{safe_name}_{timestamp}"

        # 3. Вырезаем видео
        video_file = self.media.extract_clip(video_path, start, end, filename)
        if not video_file:
            return # Если ошибка видео, дальше не идем

        # 4. Переводим
        translation = self.translator.translate(text)

        # 5. Отправляем в Anki
        self.anki.add_card(text, translation, video_file)

def run_process(video_path, start, end, text):
    try:
        proc = Processor()
        proc.process(video_path, text, float(start), float(end))
    except Exception as e:
        logger.exception(f"Критическая ошибка: {e}")