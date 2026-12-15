# KIKI & BOBBY

Кики придумывает хитрость, а Бобби с энтузиазмом помогает ей спрятаться. Детская 2D-комедия без диалогов.

[Пилот «А где кошка?» со звуком](pilot/HideAndSeek.mp4) · [Тест прыжка без звука](Jump.mp4)

![Позы Кики и Бобби](Kiki-Bobby.png)

## Прототип 2.0

В characters.py можно менять направление взгляда (look), моргание (blink), положение лапы (point), наклон головы (tilt) и высунутый язык (pant). Координаты взгляда задаются относительно лица от −1 до 1. Время m.t в секундах управляет циклическими движениями. Один контекст Cairo на процесс.

В demo.py показаны подготовка к прыжку, полёт по параболе, сжатие при приземлении и реакция Бобби. Параметры поз задаются в коде. Скелетный редактор и генерация по тексту пока не реализованы.

## Запуск

Нужны Python 3, Cairo, FFmpeg с libx264 и пакеты из requirements.txt. Для сборки pycairo в Ubuntu могут понадобиться libcairo2-dev, pkg-config и python3-dev.

~~~sh
python3 -m pip install -r requirements.txt
python3 poses.py
bash render.sh
~~~

Результат будет в build/Jump.mp4, 4 секунды, 1080 × 1920, 60 кадров/с.

## Повторная сборка пилота

Архивная версия в pilot работает независимо от нового модуля персонажей.

~~~sh
cd pilot
python3 score.py
python3 chase.py | ffmpeg -f rawvideo -pix_fmt bgra -s 720x1280 -r 24 -i - -i score.wav -c:v libx264 -pix_fmt yuv420p -crf 16 -c:a aac -b:a 160k pilot.mp4
~~~
