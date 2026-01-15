import logging
import re
import sys

def setup_logger():
    """Настраивает красивый вывод сообщений в консоль."""
    logger = logging.getLogger("TVS_Learning")
    logger.setLevel(logging.DEBUG)
    
    # Чтобы сообщения выводились в терминал
    handler = logging.StreamHandler(sys.stdout)
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    
    if not logger.handlers:
        logger.addHandler(handler)
        
    return logger

# Создаем объект логгера, чтобы использовать его везде
logger = setup_logger()

def clean_subtitle_text(text: str) -> str:
    """Убирает HTML теги и лишние пробелы."""
    if not text:
        return ""
    # Удаляем теги типа <i>, <b>, <font>
    text = re.sub(r'<[^>]+>', '', text)
    # Удаляем переносы строк, делаем одну длинную строку
    text = text.replace('\n', ' ').strip()
    return text