import subprocess
from pathlib import Path
from .utils import logger
from .config import cfg

class MediaExtractor:
    @staticmethod
    def extract_clip(input_path: str, start: float, end: float, output_name: str) -> Path | None:
        duration = end - start
        if duration <= 0:
            return None

        output_file = cfg.OUTPUT_MEDIA_DIR / f"{output_name}.mp4"
        
        # Точная резка: ставим -ss ДО -i
        cmd = [
            "ffmpeg", "-y",
            "-ss", str(start),          # Режем точно с начала субтитра
            "-t", str(duration),        # Длительность ровно по субтитру
            "-i", input_path,
            "-c:v", "libx264",
            "-preset", "ultrafast",     # Скорость!
            "-crf", "28",
            "-c:a", "aac",
            "-map_metadata", "-1",      # Убираем лишние метаданные
            str(output_file)
        ]
        # ... далее код запуска subprocess как был

        try:
            # Запускаем команду. Мы скрываем лишний текст (stdout), но ловим ошибки (stderr)
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            logger.info(f"Видео сохранено: {output_file.name}")
            return output_file
        except subprocess.CalledProcessError as e:
            logger.error(f"Ошибка FFmpeg: {e.stderr.decode('utf-8', errors='ignore')}")
            return None
        except Exception as e:
            logger.error(f"Общая ошибка медиа: {e}")
            return None