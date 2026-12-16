# Чорсу, Ташкент

[Снаружи, MP4](../../ChorsuOutside.mp4) · [Внутри, MP4](../../ChorsuInside.mp4) · [Площадь без героев](outside.png) · [Зал без героев](inside.png)

Две самостоятельные истории по 22,5 секунды. В каждой 540 кадров 1080×1920, 24 кадра/с, H.264 и стереодорожка AAC 48 кГц.

![Шесть моментов каждой истории](frames.jpg)

## Снаружи · A Watermelon That Flies?! 🍉 | Kiki & Bobby at Chorsu Bazaar

[Сценарные метки, голоса и эффекты](../../ChorsuOutside.json)

- 0–2,8 с. Кики перепрыгивает полосатый арбуз. У самого носа Бобби арбуз взлетает.
- 2,8–5,7 с. Под арбузом разворачивается ленточка с бантом. Это воздушный шарик!
- 5,7–11,3 с. Сначала Кики, потом Бобби, потом оба сразу пытаются поймать ленту.
- 11,3–16,8 с. Утёнок подбегает, подпрыгивает и цепляет бант крылом.
- 16,8–22,5 с. Шарик приподнимает утёнка. Малыш приземляется между друзьями, полосатый бок закрывает камеру.

#KikiAndBobby #ChorsuBazaar #Tashkent #Uzbekistan #FlyingWatermelon #KidsCartoons

## Внутри · How Heavy Is a Butterfly? 🦋 | Kiki & Bobby Inside Chorsu Bazaar

[Сценарные метки, голоса и эффекты](../../ChorsuInside.json)

- 0–2,4 с. Утёнок приземляется на левую чашу весов.
- 2,4–7,8 с. Бобби по одному кладёт три граната. Каждый плод звучит своей нотой. Стрелка останавливается посередине.
- 7,8–16,5 с. Бабочка садится то на утёнка, то на гранаты. Каждая посадка смешно наклоняет весы.
- 16,5–22,5 с. Бабочка щекочет нос Бобби. Весы наконец в равновесии.

#KikiAndBobby #ChorsuBazaar #Tashkent #Butterfly #CountingForKids #KidsCartoons

## Как использовать локации

Оба вида стилизованы. Геометрия, фрукты и орнаменты рисуются в Cairo. Фотографии в кадры не включены.

| Где | Что менять |
| --- | --- |
| [market.py](market.py) | Внешний купол, арки, тележки, световой проём, галерея, специи. Функция place(name, res, t) принимает outside или inside, масштаб кэша и секунду сцены. |
| [backgrounds.py](backgrounds.py) | Чистые планы без героев, весов и шарика. Функция background(name, width, t) возвращает поверхность Cairo. |
| [props.py](props.py) | Ленточка, чаши, стрелка, бабочка, прилавок. Для героев за прилавком рисуйте counter() после персонажей. |
| [film.py](film.py) | Тайминг, движение камеры и актёров в координатах 360×640. |
| [sound.py](sound.py) | Две оригинальные партитуры, звон, акценты и автоматическое снижение громкости под голоса. |

Виртуальные инструменты используют FluidSynth с TimGM6mb.sf2 или банком из KIKI_SOUNDFONT. [Записи животных](../../audio/voices/README.md) и [смех и шаги](../../audio/CREDITS.md) взяты из библиотеки сериала.

Команды из корня проекта. Для экономии времени сначала проверьте кадры через sheet. В режиме remix используется готовый видеопоток.

~~~sh
python3 -m uzbekistan.chorsu.backgrounds
python3 kb_render.py ChorsuOutside.json sheet --times 0.4 1.75 6.1 13.6 18.3 21.5
python3 kb_render.py ChorsuInside.json draft
python3 kb_render.py ChorsuOutside.json final
python3 kb_render.py ChorsuInside.json final
python3 kb_render.py ChorsuInside.json remix
python3 -m unittest test_uzbekistan test_voices
~~~
