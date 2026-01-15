import sys
from backend.processor import run_process

# Этот код запускается, когда MPV вызывает скрипт
if __name__ == "__main__":
    # MPV передает нам аргументы по порядку:
    # 1: путь к видео
    # 2: начало (сек)
    # 3: конец (сек)
    # 4: текст субтитра
    
    if len(sys.argv) < 5:
        print("Ошибка: мало аргументов")
    else:
        video_path = sys.argv[1]
        start = sys.argv[2]
        end = sys.argv[3]
        # Собираем текст (иногда он разбивается пробелами)
        text = " ".join(sys.argv[4:])
        
        run_process(video_path, start, end, text)