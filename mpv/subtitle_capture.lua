local utils = require 'mp.utils'

-- Путь к твоему main.py (используем двойные слэши для Windows)
local SCRIPT_PATH = "C:\\Users\\ASCENSION\\Desktop\\PROJECTS\\TVS learning\\main.py"
local PYTHON_PATH = "python" 

function export_to_anki()
    local text = mp.get_property("sub-text")
    local start = mp.get_property_number("sub-start")
    local finish = mp.get_property_number("sub-end")
    local v_path = mp.get_property("path")

    if not text or text == "" then 
        mp.osd_message("Субтитры не найдены")
        return 
    end

    mp.osd_message("Запуск захвата...")

    local args = {
        PYTHON_PATH,
        SCRIPT_PATH,
        v_path,
        tostring(start),
        tostring(finish),
        text
    }

    -- Запускаем detached (в фоне), чтобы плеер не зависал
    utils.subprocess_detached({args = args})
    mp.osd_message("Фраза отправлена!")
end

-- Привязываем к клавише 'a'
mp.add_key_binding("a", "capture_sub", export_to_anki)