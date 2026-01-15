import os
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Config:
    # Определяем путь к папке проекта
    BASE_DIR: Path = Path(__file__).parent.parent
    
    # Где будут лежать вырезанные кусочки видео
    OUTPUT_MEDIA_DIR: Path = BASE_DIR / "output" / "media"
    
    # Настройки для связи с Anki
    ANKI_URL: str = "http://localhost:8765"
    DECK_NAME: str = "TVS_English"  # Название колоды в Anki
    MODEL_NAME: str = "VideoSentence"  # Тип карточки
    
    # Настройки перевода
    SOURCE_LANG: str = "en"
    TARGET_LANG: str = "ru"

    def __post_init__(self):
        # Эта строчка сама создаст папки для видео, если их нет
        self.OUTPUT_MEDIA_DIR.mkdir(parents=True, exist_ok=True)

# Создаем объект настроек для использования в других файлах
cfg = Config()