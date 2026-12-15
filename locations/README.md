# Дубай для Kiki & Bobby

[Видеообзор десяти мест, 20 с](previews/DubaiTour.mp4) · [Общий лист](previews/catalog.jpg) · [Пример с героями](example.json) · [Код сцен](scenes.py)

Выберите кадр и скопируйте ключ из второго столбца в поле `location` сценария. Видеоряд в обзоре идёт сверху вниз по таблице, по две секунды на место. В колонке Y указана рекомендуемая высота линии опоры лап на сцене 360 × 640. Щёлкните по превью, чтобы открыть его крупнее.

| Кадр | Ключ и место | Что движется | Y | Идея для следующей серии |
|---|---|---|---:|---|
| [<img src="previews/downtown.png" width="128" alt="downtown">](previews/downtown.png) | `downtown`<br>Downtown · Dubai Fountain<br>00:00 | Фонтаны, самолёт, жирафы на самокатах | 517 | Кики дирижирует фонтанами. Последняя струя повторяет чих Бобби. |
| [<img src="previews/kite_beach.png" width="128" alt="kite_beach">](previews/kite_beach.png) | `kite_beach`<br>Kite Beach · Burj Al Arab<br>00:02 | Воздушный змей, прибой | 505 | Хвост воздушного змея щекочет нос спящему Бобби. |
| [<img src="previews/bluewaters.png" width="128" alt="bluewaters">](previews/bluewaters.png) | `bluewaters`<br>Bluewaters · Ain Dubai<br>00:04 | Колесо, блики, жирафы на самокатах | 516 | Краб считает кабинки и снова и снова приветствует одну и ту же. |
| [<img src="previews/marina.png" width="128" alt="marina">](previews/marina.png) | `marina`<br>Dubai Marina Walk<br>00:06 | Яхты, самолёт | 514 | Бобби машет каждой яхте. Из последней машет Кики. |
| [<img src="previews/zabeel.png" width="128" alt="zabeel">](previews/zabeel.png) | `zabeel`<br>Zabeel Park · Dubai Frame<br>00:08 | Жирафы на самокатах, блики на раме | 512 | Кики пытается сделать портрет. В рамку каждый раз въезжает жираф. |
| [<img src="previews/sheikh_zayed.png" width="128" alt="sheikh_zayed">](previews/sheikh_zayed.png) | `sheikh_zayed`<br>Sheikh Zayed Road · Emirates Towers<br>00:10 | Метро, машины, такси, самолёт | 533 | Кики и Бобби ищут жёлтую машину с тротуара за оградой. |
| [<img src="previews/creek.png" width="128" alt="creek">](previews/creek.png) | `creek`<br>Dubai Creek · Al Fahidi<br>00:12 | Лодки абра | 518 | Краб управляет лодкой из скорлупы и обгоняет настоящую абру. |
| [<img src="previews/atlantis.png" width="128" alt="atlantis">](previews/atlantis.png) | `atlantis`<br>Palm Jumeirah · Atlantis<br>00:14 | Яхта, самолёт | 516 | Бобби строит дворец из песка. Утёнок требует бассейн. |
| [<img src="previews/miracle.png" width="128" alt="miracle">](previews/miracle.png) | `miracle`<br>Dubai Miracle Garden<br>00:16 | Бабочки, жирафы на самокатах | 517 | Бабочка садится на шлем. Жираф ищет её на каждом цветке. |
| [<img src="previews/dunes.png" width="128" alt="dunes">](previews/dunes.png) | `dunes`<br>Dubai Desert · Hot Air Balloons<br>00:18 | Четыре воздушных шара | 521 | Кики пытается поймать тень воздушного шара, а Бобби ложится в неё спать. |

## Сценарий за минуту

В [example.json](example.json) уже есть Кики, Бобби, камера и звук. Скопируйте его, поменяйте ключ места и при необходимости отрегулируйте координаты героев. Поле `live` управляет транспортом, прохожими, бабочками и змеем. При выключении остаются естественные движения среды, включая фонтаны и воду. Поле `riders` позволяет убрать только жирафов. Оба флага по умолчанию включены. Прежние JSON без `location` работают как раньше.

~~~json
{
  "duration": 4,
  "location": "marina",
  "live": true,
  "riders": false,
  "actors": []
}
~~~

![Кики и Бобби на набережной](previews/example.jpg)

Из корня проекта запускайте только нужный режим. Для проверки одной позы достаточно команды sheet.

~~~sh
python3 kb_render.py locations/example.json sheet --times 1.1 2.7
python3 kb_render.py locations/example.json draft
python3 kb_render.py locations/example.json final
~~~

## Где что менять

| Файл | Назначение |
|---|---|
| [scenes.py](scenes.py) | Реестр LOCATIONS, цвета неба, координаты, порядок слоёв и состав каждого места |
| [landmarks.py](landmarks.py) | Здания, фонтаны, колесо, лодки, цветочные арки и шары |
| [traffic.py](traffic.py) | Машины, самолёт, метро и два жирафа на самокатах |
| [artwork.py](artwork.py) | Пальмы, цветы, вода, дорожки, ограждения и силуэты города |
| [preview.py](preview.py) | Один фон или весь набор в PNG, общий лист, проверка с героями |
| [tour.py](tour.py) | Видеообзор в порядке реестра с инструментальной дорожкой |
| [../studio.py](../studio.py) | Выбор сцены по JSON |
| [../dubai.py](../dubai.py) | Вход для старых постановок. Ключи jbr и jumeirah сохранены |
| [../test_locations.py](../test_locations.py) | Проверки десяти сцен и прежних сценариев |

## Подключение из Python

После установки Cairo-контекста в `characters.c` и масштаба сцены 360 × 640 вызывайте фон до отрисовки героев. Координата X растёт вправо, Y вниз. Аргумент scroll измеряется в единицах сцены. Для панорамы держите его в пределах примерно ±120, чтобы ориентир оставался в кадре. Локации стилизованы, маршруты и масштабы условны.

~~~python
from locations import background, giraffe, car, jet
from acting import act
import characters as m
import art

def shot(t):
    m.t, m.painter = t, art.paint
    y = background(t, "zabeel", scroll=15*t, riders=False)
    giraffe(t, x=410-92*t, y=417, z=.78, face=-1, pink=True, speed=92)
    act("cat", t, 100, y, 1.24, 1, [(0,"watch"),(1.4,"laugh")], [])
    act("dog", t, 250, y, .64, -1, [(0,"shy"),(1.7,"shock")], [])
~~~

`background(..., decor=False)` убирает краевые пальмы и декор переднего плана. Для ручного маршрута укажите `live=False` и добавьте транспорт на нужной глубине. Самолёты и автомобили можно рисовать отдельно через `jet(x,y,z,face=1)` и `car(t,x,y,z,"ffb429",face=1,taxi=False)`. Для машин используйте дорожный слой внутри `metro`, до ограждения. У самоката `speed` задаёт частоту толчков и вращение колёс. Горизонтальное перемещение задавайте через X.

## Проверка и повторная сборка

Исходники процедурные. PNG служат для выбора сцены. Для финального кадра движок заново рисует векторные слои.

~~~sh
python3 -m locations.preview marina
python3 -m locations.preview miracle --cast
python3 -m locations.preview downtown --clean
python3 -m locations.preview --width 540 --out locations/previews
python3 -m locations.tour
python3 -m unittest test_locations test_rig test_ducky
~~~

По умолчанию отдельные PNG 1080 × 1920 попадают в build/locations, а обзор в build/DubaiTour.mp4. При изменении сцен обновите обзор в previews и сверяйте порядок с LOCATIONS. Для шаблона с актёрами используйте обычный JSON. При нестандартной постановке передайте в background имя из таблицы.
