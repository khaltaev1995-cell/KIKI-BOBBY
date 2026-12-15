# Париж под снегом

Два самостоятельных рилса по 22,5 секунды. Формат 9∶16, 1080×1920, 24 кадра/с, H.264 и AAC stereo 48 кГц.

![По шесть кадров из каждого рилса](frames.jpg)

## [Who Stole the Snowman’s Scarf? 🧣 | Kiki & Bobby in Paris](../ParisScarf.mp4)

[Таймкоды, голоса, эффекты](../ParisScarf.json)

- 0–6,2 с. Ветер срывает шарф со снеговика и завязывает Бобби глаза. Кики тянет за край.
- 6,2–12,4 с. Шарф вырывается из лап. Из сугроба выглядывает замёрзший утёнок.
- 12,4–17,4 с. Кики укутывает малыша. Снеговик подмигивает.
- 17,4–22,5 с. С его шляпы летит снег. У друзей появляются одинаковые снежные шапки.

#KikiAndBobby #SnowyParis #Snowman #FunnyAnimals #KidsCartoons #Reels

## [The Duck Who Raced in a Hat! 🛷 | Kiki & Bobby in Paris](../ParisSled.mp4)

[Таймкоды, голоса, эффекты](../ParisSled.json)

- 0–5,8 с. Санки взлетают на кочке. Розовый берет слетает с головы Кики.
- 5,8–13,7 с. Берет превращается в санки для утёнка. Малыш первым пересекает финишную черту.
- 13,7–22,5 с. Победитель подпрыгивает и возвращает Кики берет. Сам остаётся на нём.

#KikiAndBobby #SledRace #FunnyDuck #ParisInWinter #KidsCartoons #Reels

## Для следующих серий

[Город](city.py) содержит Эйфелеву башню, мост, дома, отражения и падающий снег. [Реквизит и костюмы](props.py) включают берет, вязаную шапку, шарф, снеговика и санки. Шапки вращаются вместе с головой внутри модели персонажа. В [сценах](film.py) камера работает в вертикальных координатах 360×640. Открытие рта и [сведение](music.py) используют одни таймкоды. Для новых серий доступны [записи животных](../audio/voices/README.md) и [смех](../audio/CREDITS.md).

Партитуры вальса и польки созданы для этих рилсов. Нужны Python 3, [пакеты проекта](../requirements.txt), Cairo, FFmpeg, ffprobe и FluidSynth. Инструменты рендера взяты из системного TimGM6mb.sf2 (Tim Brechbill, David Bolton, GPL-2). Для другого банка задайте KIKI_SOUNDFONT.

Из корня репозитория можно быстро проверить отдельные кадры, собрать видео или заменить только звук.

~~~sh
python3 kb_render.py ParisScarf.json sheet --times 0.3 2.5 5.7 13.5 17.6 20
python3 kb_render.py ParisScarf.json final
python3 kb_render.py ParisSled.json final
python3 kb_render.py ParisSled.json remix
python3 -m unittest test_paris test_voices test_office test_shorts
~~~
