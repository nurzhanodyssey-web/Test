# ПОЛНЫЙ ПРОЕКТ: The Most Expensive Mistake in History

Один файл со всем: резюме проекта, полный сценарий (167 кадров), озвучка EN и RU, промты на картинки (кадры 1–34).

Оглавление: ЧАСТЬ 1 Резюме; ЧАСТЬ 2 Полный сценарий; ЧАСТЬ 3 Озвучка EN; ЧАСТЬ 4 Озвучка RU; ЧАСТЬ 5 Промты на картинки 1–34.

---

# ЧАСТЬ 1. РЕЗЮМЕ ПРОЕКТА

# Резюме проекта: YouTube-видео "The Most Expensive Mistake in History"

Этот файл — передача контекста из чата claude.ai в Claude Code. Общение с пользователем ведётся **на русском**, промты для ИИ — **на английском**. Пользователь не знает английский, поэтому всё важное объясняй по-русски.

## 1. Что делаем

- AI-производство YouTube-видео в формате "цепочка реальных исторических ошибок по возрастанию цены" (референс-канал в духе Jack Pockets: холодный старт-крючок, рост ставок, ироничный тон, философская концовка).
- Длительность ~9–10 минут, озвучка **на английском**, ~1400 слов (~150 слов/мин).
- Вывод в конце: настоящая цена любой ошибки — страх признать её вовремя.
- Сейчас проект на этапе **монтажа** и подбора доп. материалов (обложка, сток-видео, стиль анимации).

## 2. Файлы, которые должны лежать рядом с этим резюме

| Файл | Что внутри |
|---|---|
| `most-expensive-mistake-script.md` | Полный сценарий: 167 пронумерованных кадров (озвучка EN + описание "На экране"), 13 сегментов, 30 кадров с пометкой 🎬 (анимируются) |
| `most-expensive-mistake-voiceover.txt` | Чистый текст озвучки EN (1415 слов) |
| `most-expensive-mistake-voiceover-RU.md` | Перевод озвучки на русский (только для понимания) |
| `image-prompts.md` | Промты на картинки, **только кадры 1–34** |

**Важно:** полный набор из 167 промтов на картинки и 30 промтов на анимацию выдавался в чате, а в файл не сохранён целиком. Его нужно **перегенерировать** из сценария (описание кадра есть в строке "На экране") по шаблонам из раздела 4.

## 3. Структура сценария (номера кадров)

1. Hook, 1–9 (письмо не тому человеку → $340M)
2. Mizuho, Токио 2005, опечатка трейдера, 10–21 ($340M)
3. Knight Capital, Нью-Йорк 2012, сбой ПО за 45 минут, 22–34 ($440M)
4. Blockbuster/Netflix и Excite/Google, упущенные сделки, 35–51
5. NASA Mars Climate Orbiter 1999, фунты против ньютонов, 52–57 ($327M)
6. Джеральд Ратнер, речь 1991, 58–71 (~£500M)
7. Стив Уинн и Пикассо, локоть, 2006, 72–84 ($16M разницы)
8. Корабль "Ваза", Стокгольм 1628, 85–99
9. Линия Мажино, 100–113
10. Deepwater Horizon 2010, 114–126 ($65B)
11. Финансовый кризис 2008, 127–139 ($22T)
12. Чернобыль 1986, 140–152 ($700B)
13. Финал: климат ($100T+) и философский вывод, 153–167

Кадры с 🎬 (30 шт.): 3, 8, 14, 20, 26, 33, 39, 41, 51, 55, 66, 69, 79, 83, 91, 94, 96, 104, 111, 120, 122, 127, 135, 139, 145, 152, 153, 157, 163, 166.

## 4. Визуальный стиль А (основной): 3D CGI-инфографика

Стиль референса: чистый минималистичный 3D-рендер на сетке, цветные блоки-"стоимости", человечек для масштаба, чёрный или белый фон.

**Блок стиля (в конец каждого промта на картинку):**
```
clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), clean corporate data-visualization aesthetic, soft contact shadows, matte plastic material with gentle specular highlights, 16:9, ultra clean, high detail
```

**Персонажи и объекты (дословно повторять в промтах):**
- **Scale Man:** `a small simplified 3D cartoon human figure with rounded soft features, no facial details, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes`
- **Value Block:** `a clean 3D rectangular block or cube, flat solid color` (зелёный = мало, малиново-розовый = много)
- **Comparison Grid Floor:** `a light gray-white perspective grid floor extending to the horizon under a plain pale sky-blue gradient`

**Правила:**
- В промтах просить `no text, no letters, no numbers, no logos`. Нейросети портят текст и цифры, подписи, суммы и стрелки добавляются в монтаже (белый шрифт, красные стрелки, как в референсе).
- Пользователь счёл первые версии промтов "недетализированными": делать более подробными, с позой, действием, ракурсом, светом, материалами, композицией и пустым местом под подписи.

**Шаблон анимации (Google Veo, из готовой картинки):**
```
Animate this clean minimalist 3D CGI infographic scene, perfectly preserving the original render style, flat colors, lighting, and composition. Subtle limited motion only: <конкретное движение>. Camera locked, no zoom, no pan. No new objects, no added photorealism or extra texture detail, no style drift, no added text or sound. Smooth looping motion, ~5 seconds.
```
Исключения: у кадров с отъездом/наездом камеры (3, 41, 152, 153, 166) камера двигается медленно, это и есть смысл кадра. Для длинных сцен можно использовать режим "первый + последний кадр".

## 5. Визуальный стиль Б: мультяшный 3D в духе Zack D. Films

Пользователь прислал короткое видео канала. Разбор: 3D как в игровом движке, персонажи с лицами и одеждой, яркое небо, зелёные холмы, динамичные ракурсы, неоновая зелёная обводка на важных объектах, белые субтитры с чёрной обводкой, жёлтые крупные цифры. Пользователь просил **менее реалистично**, как мультфильм.

**Блок стиля Б:**
```
stylized 3D animated cartoon render, simplified smooth shapes, slightly exaggerated proportions, large expressive eyes and faces, soft clean textures, not photorealistic, bright cheerful saturated colors, vivid sky-blue background, soft daylight, gentle shadows, dynamic low and wide camera angle, shallow depth of field, clean uncluttered environment
```
Субтитры: 2–4 слова в кадре (`Subtitle text at the bottom center: "ONE TINY MISTAKE" in bold white rounded sans-serif with thick black outline, spelled exactly as written`), иначе делать в монтаже.

**Рекомендованное сочетание:** истории про людей и события (Mizuho, Vasa, Ратнер, Чернобыль) в стиле Б, сравнения сумм и "линия ошибок" в стиле А.

**Чем Zack D. Films делает такое** (по открытым источникам, портфолио фрилансеров): Blender (рендер Cycles), After Effects, иногда Cinema 4D, монтаж в DaVinci Resolve; большая команда аниматоров. Это десктопный софт. Для пользователя реалистичен путь через ИИ (картинка плюс Veo/Kling) или простые уроки Blender + Mixamo.

## 6. Что уже придумали сверх сценария

### Первый кадр (крючок)
Два варианта с готовыми промтами (картинка + анимация): **A**, башня из пачек денег рядом с человечком; **B**, контраст масштаба (две картинки старт/финал и отъезд камеры, Veo first+last frame), рекомендован как лучший.

### Линия ошибок (аналог "линии самых дорогих вещей" из референса)
Ряд из 12 предметов на сетке по возрастанию суммы: человечек на зелёном блоке, порванная картина (Уинн), зонд NASA, монитор (Mizuho), серверная стойка (Knight), серьги (Ратнер), корабль (Ваза), бункер (Мажино), нефтяная платформа, реактор с градирней, банк с трещинами (2008), глобус (климат). Подписи сумм добавляются в монтаже. Если ИИ запутывается на 12 предметах, генерировать по 6 и склеивать.

### Отдельные сцены с готовыми промтами (картинка + анимация)
- Человечек покупает жёлтый шарик-смайлик (две вытянутые чёрные овальные глаза и широкая улыбка с загнутыми кончиками).
- Человечек случайно отправляет сообщение не тому человеку.
- Человечек разливает кофе на ноутбук.
- Mizuho-трейдер и корабль "Ваза" в стиле Б.

### Референс-видео пользователя (≈9 мин, 1080p)
Смесь типов кадров: 3D-сцены на сетке; сток-видео (города, МКС, космос, Капитолий ночью); спутниковые карты Google Earth с красной меткой/стрелкой; архивные фото и картины; графики; руки с предметами. Везде: мелкие подписи, красные стрелки, виньетка, медленный зум на статике, жёсткие склейки.

### Куда ставить реальные кадры вместо ИИ
Токио (10–21), Нью-Йорк (22–34), Лондон (58–71), Стокгольм/музей "Вазы" (85–99), океан и платформы (114–126), Чернобыль/Припять, лучший вариант, много реальных дрон-кадров (140–152), Земля из космоса NASA (153–167). Простую стоковую анимацию можно взять для часов/секундомера (26, 30), падающего графика (28, 69, 139), прогресс-бара (34), газет (67), календаря (113), монет (134).

### Источники и поисковые запросы
Сток: Pexels, Pixabay, Videvo (бесплатно), Storyblocks, Artgrid, Pond5 (платно); космос: NASA Image Library; архив: Wikimedia Commons, Library of Congress, archive.org; карты: Google Earth Studio/Pro (с указанием Google Earth). Не брать новостные кадры CNN/BBC (риск жалоб). Запросы: `wildfire aerial`, `oil rig fire`, `oil spill ocean aerial`, `Chernobyl drone`, `Pripyat abandoned`, `stock market crash`, `planet earth black background`, `abandoned city aerial`.

### Монтаж (рекомендации)
Озвучка на таймлайн, под каждую фразу свой кадр, 2–4 секунды на кадр, жёсткие склейки без эффектных переходов, на статике медленный зум (100→110%), подписи мелким белым шрифтом, красные стрелки с анимацией появления, виньетка, тихая музыка и лёгкие звуки на акцентах. Движение на статичных картинках: кейфреймы масштаба, 3D Photo/Parallax в CapCut, либо Veo/Kling image-to-video.

## 7. Упаковка

**Название (лучший вариант):** `The Most Expensive Mistakes in History`. Другие: `From $340 Million to $100 Trillion: History's Costliest Mistakes`, `The Most Expensive Mistake Ever Made`, `One Click Cost $340 Million. Then It Got Worse.`, `Every Mistake Here Costs More Than the Last`.

**Обложка:** три вертикальные панели с тонкими белыми разделителями, сумма крупно сверху каждой (белый Impact/Anton с чёрной обводкой), цветовая градация (референс: зелёный, синий, чёрный).
- Вариант 1: $340M (клавиатура), $65B (нефтяная платформа/разлив), $100T (Земля).
- Вариант 2 (цветом): зелёная ($340M, палец над клавишей), красная ($22T, треснувший банк), чёрная ($100T, обугленная Земля).
- Первая версия пользователя: Мона Лиза / платформа / Земля. Замечания: лицо реального человека на обложке рискованно по правам, левая панель не связана с темой "ошибки", теряется градация цвета, средняя панель слишком спокойная.

## 8. Открытые задачи

1. Перегенерировать полные наборы промтов на картинки (167) и анимации (30) из сценария, но уже **в улучшенном, подробном формате** (раздел 4) и по возможности парами "картинка + анимация".
2. Решить с пользователем, какие сегменты делать в стиле А, какие в стиле Б, и какие заменить реальными сток-кадрами.
3. Помочь собрать финальную обложку и описание/теги YouTube (по запросу).
4. Если пользователь решит осваивать Blender: составить короткий учебный план (Blender → Mixamo → простая сцена).

## 9. Предпочтения пользователя

- Промты выдавать **прямо в чате отдельными code-блоками** (кнопка копирования), а не только файлом.
- Отвечать по-русски, коротко, по делу; для английских терминов давать пояснение.
- Реальные города и фотореалистичные кадры пользователь подбирает сам.

---

# ЧАСТЬ 2. ПОЛНЫЙ СЦЕНАРИЙ (167 КАДРОВ)

# THE MOST EXPENSIVE MISTAKE IN HISTORY
### Full script · English VO · ~167 shots · ~1,400 words · target runtime ≈ 9–10 min

Style block (from Step 3) and character sheet (Scale Man / Value Block / Comparison Grid Floor / Label Callout) apply to every shot below — used in the "На экране" notes as shorthand, spelled out in full in Step 6 image prompts.

🎬 = animated shot (~1 in 6, per niche pacing rule)

---

## 1. Hook

**Кадр 1**
— Озвучка: "If you made one embarrassing mistake every single day for your entire life,"
— На экране: Scale Man alone on plain black background, single spotlight, neutral pose

**Кадр 2**
— Озвучка: "you still wouldn't come close to the most expensive mistake ever made."
— На экране: small red Value Block appears beside Scale Man, already dwarfing him

**Кадр 3** 🎬
— Озвучка: "But to find that mistake, we need to travel through a graveyard of catastrophic decisions,"
— На экране: camera pulls back, a long row of dim silhouetted Value Blocks fades into the distance on the grid floor

**Кадр 4**
— Озвучка: "all starting with something you've definitely done before."
— На экране: cut to close-up of a plain smartphone icon on black background

**Кадр 5**
— Озвучка: "You've sent a text to the wrong person."
— На экране: phone screen shows a speech-bubble icon with a red X over a contact icon

**Кадр 6**
— Озвучка: "Maybe hit 'reply all' instead of just one coworker."
— На экране: a single email icon multiplies into dozens, flying outward from center

**Кадр 7**
— Озвучка: "Annoying, sure. Cost you? Your dignity — and maybe zero dollars."
— На экране: tiny "$0" label-callout beside a Scale Man with hand on face

**Кадр 8** 🎬
— Озвучка: "But somewhere out there, the exact same slip cost someone $340 million."
— На экране: the tiny Value Block rapidly grows into a massive glowing crimson tower labeled "$340M"

**Кадр 9**
— Озвучка: "And it happened because of a single click."
— На экране: extreme close-up of a mouse-cursor icon clicking, small spark of light on black

---

## 2. The $340 Million Typo (Mizuho, 2005)

**Кадр 10**
— Озвучка: "It's December 8th, 2005, on a trading floor in Tokyo."
— На экране: minimalist 3D trading-floor set, rows of simple desks, glowing monitors, black background

**Кадр 11**
— Озвучка: "A junior trader at Mizuho Securities has one simple job today."
— На экране: Scale Man variant seated at a desk, monitor glowing in front of him

**Кадр 12**
— Озвучка: "Sell one share of a small company, priced at 610,000 yen."
— На экране: monitor close-up, clean label-callout text "1 share / ¥610,000"

**Кадр 13**
— Озвучка: "Instead, he types the order backwards."
— На экране: same monitor, simplified 3D hands typing at a keyboard

**Кадр 14** 🎬
— Озвучка: "Sell 610,000 shares. Priced at 1 yen each."
— На экране: monitor text flips and swaps to "610,000 shares / ¥1" with a red flash

**Кадр 15**
— Озвучка: "He notices instantly. He tries to cancel it."
— На экране: Scale Man variant reaching toward a glowing red CANCEL button

**Кадр 16**
— Озвучка: "But Japan's stock exchange software has a bug."
— На экране: CANCEL button flickering, small error symbol overlay

**Кадр 17**
— Озвучка: "The cancel button doesn't work."
— На экране: CANCEL button greyed out with an X mark over it

**Кадр 18**
— Озвучка: "The order goes through anyway."
— На экране: a large green checkmark stamps down onto the monitor, screen flashes white

**Кадр 19**
— Озвучка: "Mizuho now owes 41 times more shares than the company had ever issued."
— На экране: a single small building-block icon surrounded by 41 duplicate icons multiplying outward

**Кадр 20** 🎬
— Озвучка: "By the time the dust settles, they've lost around $340 million."
— На экране: a crimson Value Block rises rapidly on the grid floor, label "$340M" glowing above it

**Кадр 21**
— Озвучка: "One typo. One broken button. $340 million gone."
— На экране: three small icons in a row — keyboard, broken button, dollar sign — fade to black

---

## 3. 45 Minutes (Knight Capital, 2012)

**Кадр 22**
— Озвучка: "Seven years later, at Knight Capital in New York."
— На экране: minimalist NYC skyline silhouette backdrop, single spotlight on black

**Кадр 23**
— Озвучка: "Engineers roll out new trading software to eight servers."
— На экране: a row of eight simplified server-block icons on the grid floor, glowing on one by one

**Кадр 24**
— Озвучка: "Seven of them update perfectly."
— На экране: seven server-blocks turn green with small checkmarks

**Кадр 25**
— Озвучка: "On the eighth, old dead code — dormant for years — wakes back up."
— На экране: the eighth server-block flickers red, a faint ghost-like code symbol emerges from it

**Кадр 26** 🎬
— Озвучка: "9:30 AM. The market opens."
— На экране: a large clean clock face reads 9:30, a bell icon rings above it

**Кадр 27**
— Озвучка: "That eighth server starts trading on its own."
— На экране: the red server-block pulses, thin lines shoot outward like erratic signals

**Кадр 28**
— Озвучка: "Buying high. Selling low. On 150 different stocks."
— На экране: dozens of small value-ticks flash red and green chaotically across the frame

**Кадр 29**
— Озвучка: "Completely out of control. Nobody notices."
— На экране: wide shot of an empty trading floor, the red server-block pulsing alone

**Кадр 30**
— Озвучка: "Not for 45 minutes."
— На экране: a giant clean stopwatch icon spins rapidly, red glow around its edge

**Кадр 31**
— Озвучка: "By the time someone pulls the plug, it's too late."
— На экране: Scale Man variant lunging toward a large red power-switch icon

**Кадр 32**
— Озвучка: "Knight Capital has lost $440 million."
— На экране: a crimson Value Block labeled "$440M" towers on the grid floor

**Кадр 33** 🎬
— Озвучка: "More than the entire company was worth."
— На экране: a shorter green company-value block beside it visibly crumbles

**Кадр 34**
— Озвучка: "Gone in less time than it takes to watch this video twice."
— На экране: a simple progress-bar icon drains rapidly to zero, fade out

---

## 4. The Billion-Dollar 'No' (Blockbuster/Netflix, Excite/Google)

**Кадр 35**
— Озвучка: "But some of the most expensive mistakes were never about doing something wrong."
— На экране: transition wipe, grid floor resets under a plain pale sky-blue backdrop

**Кадр 36**
— Озвучка: "They were about saying no."
— На экране: the bold word "NO" floats alone in clean label-callout text on black

**Кадр 37**
— Озвучка: "In 2000, a small DVD-by-mail startup called Netflix walks into Blockbuster's headquarters."
— На экране: two Scale Man figures face each other across a simple desk

**Кадр 38**
— Озвучка: "They offer to sell the entire company. For $50 million."
— На экране: a small green Value Block labeled "$50M" sits on the desk between them

**Кадр 39** 🎬
— Озвучка: "Blockbuster's CEO laughs them out of the room."
— На экране: one Scale Man figure throws its head back, the other walks away, the block is pushed off the desk

**Кадр 40**
— Озвучка: "Netflix is worth over a thousand times that today."
— На экране: the same small green block rapidly multiplies, stacking into a massive glowing tower

**Кадр 41** 🎬
— Озвучка: "Blockbuster is a single store in Oregon, kept alive as a tourist attraction."
— На экране: a single small building icon stands alone on the vast empty grid floor

**Кадр 42**
— Озвучка: "And it's not even the worst 'no' in history."
— На экране: bold text "NOT EVEN CLOSE" flashes briefly on black

**Кадр 43**
— Озвучка: "In 1999, Google's founders offer to sell their search engine."
— На экране: two different Scale Man figures at a desk, one holding a small glowing sphere icon

**Кадр 44**
— Озвучка: "To a company called Excite. Asking price: $750,000."
— На экране: a tiny green Value Block labeled "$750K" placed on the desk

**Кадр 45**
— Озвучка: "Excite says no too."
— На экране: a simple door icon slams shut on black background

**Кадр 46**
— Озвучка: "Google is worth more than the entire economy of most countries on Earth."
— На экране: the small glowing sphere grows to fill the entire frame, a huge label-callout dollar figure fades in

---

## 5. Lost in Translation (NASA Mars Climate Orbiter, 1999)

**Кадр 47**
— Озвучка: "Some mistakes don't need malice. Just two teams using different math."
— На экране: transition, grid floor swaps to a plain black starfield backdrop

**Кадр 48**
— Озвучка: "In 1999, NASA sends a $327 million satellite to Mars."
— На экране: a simplified minimalist 3D probe model floats on black, a small green Value Block "$327M" beside it

**Кадр 49**
— Озвучка: "One engineering team calculates thruster force in pound-seconds."
— На экране: label-callout text "lbf·s" appears beside one probe thruster

**Кадр 50**
— Озвучка: "The imperial unit."
— На экране: a small flag icon labeled "lb" pulses gently

**Кадр 51** 🎬
— Озвучка: "Another team, expecting metric, reads that same number as newton-seconds."
— На экране: a second label-callout "N·s" appears beside the same number, both glowing side by side

**Кадр 52**
— Озвучка: "Nobody catches the difference."
— На экране: the two label-callouts sit unresolved, no line connecting them

**Кадр 53**
— Озвучка: "The spacecraft approaches Mars at the wrong angle."
— На экране: the probe model drifts off a dotted trajectory line toward a red planet sphere

**Кадр 54**
— Озвучка: "Dips too low into the atmosphere."
— На экране: the probe model enters a thin glowing red atmosphere layer around the planet

**Кадр 55** 🎬
— Озвучка: "And disintegrates."
— На экране: the probe model breaks into simplified geometric fragments in a flash of light

**Кадр 56**
— Озвучка: "$327 million. Nine months of travel."
— На экране: the earlier Value Block crumbles into pieces on the grid floor

**Кадр 57**
— Озвучка: "Gone, because two teams never agreed on a unit of measurement."
— На экране: fade to the two unresolved label-callouts one last time, then black

---

## 6. 'Total Crap' (The Ratner Speech, 1991)

**Кадр 58**
— Озвучка: "Not every mistake needs an explosion."
— На экране: transition, a warm-toned spotlight replaces the black starfield

**Кадр 59**
— Озвучка: "Sometimes all it takes is a microphone."
— На экране: a simplified 3D podium with a microphone icon, spotlight above

**Кадр 60**
— Озвучка: "1991. Gerald Ratner runs the biggest jewelry chain in Britain."
— На экране: a suited Scale Man variant stands behind the podium, confident pose

**Кадр 61**
— Озвучка: "He's giving a speech to hundreds of business leaders."
— На экране: wide shot, small rows of seated silhouettes facing the podium

**Кадр 62**
— Озвучка: "Feeling confident. Maybe a little too confident."
— На экране: close-up on the suited figure, chest puffed out, chin raised

**Кадр 63**
— Озвучка: "He jokes that one of his products is, quote, 'total crap.'"
— На экране: a simplified decanter-set icon on a pedestal beside the podium, a large red X label-callout over it

**Кадр 64**
— Озвучка: "He says his earrings are cheaper than a prawn sandwich."
— На экране: a small jewelry-box icon beside a simplified sandwich icon, comparison arrows between them

**Кадр 65**
— Озвучка: "And probably won't last as long either."
— На экране: the jewelry-box icon cracks into pieces

**Кадр 66** 🎬
— Озвучка: "The room laughs."
— На экране: the rows of seated silhouettes tilt back, simple laughing-mouth icons pop above them

**Кадр 67**
— Озвучка: "The next morning, every newspaper in the country runs the quote."
— На экране: a stack of simplified newspaper icons fans out across the grid floor

**Кадр 68**
— Озвучка: "Customers stop buying."
— На экране: a storefront icon with a "CLOSED" label-callout sliding down over it

**Кадр 69** 🎬
— Озвучка: "In days, his company loses nearly £500 million in value."
— На экране: a crimson stock-line graph plunges sharply downward on a clean chart backdrop

**Кадр 70**
— Озвучка: "His name is still used as a warning in business schools today."
— На экране: a simplified chalkboard icon with a label-callout, no face or name shown

**Кадр 71**
— Озвучка: "'Don't do a Ratner.'"
— На экране: bold quoted text fades in alone on black, then fades out

---

## 7. The $16 Million Elbow (Steve Wynn's Picasso, 2006)

**Кадр 72**
— Озвучка: "Art has its own expensive mistakes."
— На экране: transition to a soft gallery-style spotlight on plain background

**Кадр 73**
— Озвучка: "And one of the best involves a Picasso, and an elbow."
— На экране: a simplified framed abstract-art icon (generic geometric shapes, not a reproduction) rests on an easel

**Кадр 74**
— Озвучка: "2006. Casino owner Steve Wynn just agreed, with a handshake, to sell his Picasso."
— На экране: two Scale Man figures shake hands beside the framed art icon

**Кадр 75**
— Озвучка: "For $139 million. The most expensive art sale in history."
— На экране: a green Value Block labeled "$139M" rises beside the framed art icon

**Кадр 76**
— Озвучка: "That same week, he's showing the painting off to friends."
— На экране: a small cluster of Scale Man silhouettes gathers around the easel

**Кадр 77**
— Озвучка: "He's telling a story. Gesturing with his hands."
— На экране: the central figure mid-gesture, arm extended dramatically

**Кадр 78**
— Озвучка: "Standing a little too close."
— На экране: the same figure's elbow nears the framed art icon's edge

**Кадр 79** 🎬
— Озвучка: "His elbow goes straight through the canvas."
— На экране: a sharp tear-line rips across the framed art icon, flash of white light

**Кадр 80**
— Озвучка: "A six-inch tear, right through eighty years of art history."
— На экране: close-up on the torn frame, jagged edges, a small label-callout marking the tear

**Кадр 81**
— Озвучка: "The sale collapses instantly."
— На экране: the green Value Block "$139M" shatters into fragments

**Кадр 82**
— Озвучка: "It takes years, and a full restoration, before he sells it again."
— На экране: the framed art icon slowly mends, its seam glowing then smoothing over

**Кадр 83** 🎬
— Озвучка: "This time, for $155 million."
— На экране: a new, taller green Value Block labeled "$155M" rises beside the restored frame

**Кадр 84**
— Озвучка: "A $16 million typo. Made with an elbow."
— На экране: a simplified elbow icon beside a small label-callout reading "+$16M," fade to black

---

## 8. The Ship That Sank in 20 Minutes (The Vasa, 1628)

**Кадр 85**
— Озвучка: "Go back further. Stockholm, 1628."
— На экране: transition, cool blue harbor-toned backdrop, grid floor becomes a stylized water surface

**Кадр 86**
— Озвучка: "A king wants to build the most powerful warship in the world."
— На экране: a generic royal-robed Scale Man figure gestures toward a simplified ship-hull icon

**Кадр 87**
— Озвучка: "He orders extra cannons. Extra decks. Extra everything."
— На экране: the ship-hull icon grows extra deck layers and small cannon icons stack on top

**Кадр 88**
— Озвучка: "His shipbuilders warn him: it's too heavy on top."
— На экране: a smaller Scale Man figure beside the ship, a caution-symbol label-callout above it

**Кадр 89**
— Озвучка: "He doesn't listen."
— На экране: the royal figure turns away with a dismissive gesture

**Кадр 90**
— Озвучка: "His name was King Gustav II Adolf."
— На экране: a simple label-callout beside the royal figure's silhouette, no facial detail

**Кадр 91** 🎬
— Озвучка: "And he was not a man used to hearing 'no.'"
— На экране: the royal figure stands tall, a crown icon glinting under the spotlight

**Кадр 92**
— Озвучка: "The ship launches on its maiden voyage."
— На экране: the fully built ship icon glides onto the stylized water surface

**Кадр 93**
— Озвучка: "It sails less than a mile."
— На экране: a short dotted trajectory line trails behind the ship icon

**Кадр 94** 🎬
— Озвучка: "A gust of wind hits it."
— На экране: a simplified wind-swirl graphic sweeps across the frame toward the ship

**Кадр 95**
— Озвучка: "And the most powerful warship in the world tips over."
— На экране: the ship icon tilts sharply to one side, cannon icons sliding

**Кадр 96** 🎬
— Озвучка: "It sinks in the middle of the harbor."
— На экране: the ship icon slips beneath the stylized water surface, ripples expanding outward

**Кадр 97**
— Озвучка: "In front of the entire city."
— На экране: a small cluster of silhouetted figures lines a distant shore, watching

**Кадр 98**
— Озвучка: "The cost? An estimated 5% of Sweden's entire economy that year."
— На экране: a small green Value Block beside a much larger pale block labeled "Sweden's Economy"

**Кадр 99**
— Озвучка: "It stayed at the bottom of the sea for 333 years."
— На экране: a faded, muted-color ship silhouette rests on the seafloor under a dark blue gradient

---

## 9. The Wall They Walked Around (The Maginot Line)

**Кадр 100**
— Озвучка: "Now let's go to war."
— На экране: transition, backdrop shifts to a stylized simplified map in soft muted greens

**Кадр 101**
— Озвучка: "Because militaries make expensive mistakes too."
— На экране: a simplified outline map of Western Europe, no political labels

**Кадр 102**
— Озвучка: "Just with bigger price tags, and higher stakes."
— На экране: a large crimson Value Block placeholder rises at the edge of the map

**Кадр 103**
— Озвучка: "After World War I, France is terrified of another German invasion."
— На экране: the map zooms toward the France–Germany border line, a pulsing red glow along it

**Кадр 104** 🎬
— Озвучка: "So they spend billions building the most advanced defensive wall in the world."
— На экране: a long fortified-wall icon extrudes along the border, glowing gold as it builds

**Кадр 105**
— Озвучка: "The Maginot Line. Underground bunkers. Retractable gun turrets."
— На экране: a cutaway icon shows a simplified underground chamber and a turret popping up from the wall

**Кадр 106**
— Озвучка: "Air conditioning. Its own railway system."
— На экране: a small train icon slides along a track beneath the wall

**Кадр 107**
— Озвучка: "There's just one problem."
— На экране: a caution-symbol label-callout appears above the wall

**Кадр 108**
— Озвучка: "The wall doesn't cover the border with Belgium."
— На экране: the wall icon visibly stops short, a gap glowing on the map

**Кадр 109**
— Озвучка: "Because that stretch runs through the Ardennes forest."
— На экране: a simplified dense forest-texture icon fills the gap on the map

**Кадр 110**
— Озвучка: "And French generals are certain no army could move tanks through those trees."
— На экране: a small crossed-out tank icon sits over the forest patch

**Кадр 111** 🎬
— Озвучка: "In 1940, the German army moves tanks through those trees."
— На экране: a row of simplified tank icons emerges from the forest patch, moving forward

**Кадр 112**
— Озвучка: "They simply walk around the most expensive wall ever built."
— На экране: the tank icons curve past the end of the wall icon, which fades to grey

**Кадр 113**
— Озвучка: "France falls in six weeks."
— На экране: a simplified calendar icon flips rapidly through pages, fade to black

---

## 10. 87 Days (Deepwater Horizon, 2010)

**Кадр 114**
— Озвучка: "Fast forward to April 20th, 2010. The Gulf of Mexico."
— На экране: transition to a stylized deep-blue ocean grid with a simplified oil-rig icon

**Кадр 115**
— Озвучка: "On BP's Deepwater Horizon drilling rig, warning signs are flashing."
— На экране: small red warning-light icons blink along the rig structure

**Кадр 116**
— Озвучка: "Pressure tests are coming back wrong."
— На экране: a simplified gauge-dial icon shows its needle in a red zone

**Кадр 117**
— Озвучка: "Workers raise concerns."
— На экране: small Scale Man figures on the rig platform, one gestures upward with a label-callout

**Кадр 118**
— Озвучка: "Management decides the warnings aren't worth the delay."
— На экране: the caution-symbol label-callout is dismissed by a swiping gesture

**Кадр 119**
— Озвучка: "They keep drilling."
— На экране: a simplified drill-bit icon continues downward into the ocean floor

**Кадр 120** 🎬
— Озвучка: "The well blows out."
— На экране: a burst of dark particle-effect erupts upward from the base of the rig

**Кадр 121**
— Озвучка: "Eleven workers die."
— На экране: eleven small pale silhouette dots dim quietly on the grid floor

**Кадр 122** 🎬
— Озвучка: "And for 87 days, oil pours into the ocean."
— На экране: a dark stain spreads steadily across the blue ocean grid

**Кадр 123**
— Озвучка: "Non-stop. At a rate no one can fully stop."
— На экране: the stain keeps growing, small failed-attempt icons flicker near the rig

**Кадр 124**
— Озвучка: "By the time it's over, the spill costs BP more than $65 billion."
— На экране: a crimson Value Block labeled "$65B" rises beside the now-large dark stain

**Кадр 125**
— Озвучка: "In cleanup, fines, and settlements."
— На экране: three small label-callouts stack beside the Value Block

**Кадр 126**
— Озвучка: "All because a handful of executives decided a delay was more expensive than the risk."
— На экране: slow pull-back reveals the full dark stain across the ocean grid, fade to black

---

## 11. The Bubble (2008 Financial Crisis)

**Кадр 127** 🎬
— Озвучка: "Some mistakes are so big, no single person gets the blame."
— На экране: transition to a stylized city-of-banks skyline silhouette in muted grey tones

**Кадр 128**
— Озвучка: "Early 2000s. Banks across America hand out millions of home loans."
— На экране: small house-shaped icons multiply rapidly across the grid floor

**Кадр 129**
— Озвучка: "To people who can't actually afford them."
— На экране: the house icons pair with small red caution label-callouts

**Кадр 130**
— Озвучка: "They bundle these risky loans into complex financial products."
— На экране: the house icons fold together into a single glowing block labeled "bundle"

**Кадр 131**
— Озвучка: "And sell them as safe investments to the entire world."
— На экране: the bundled block launches outward across a simplified globe icon

**Кадр 132**
— Озвучка: "Everyone up the chain knows the loans are shaky."
— На экране: caution-symbol label-callouts appear at several points along a vertical chain icon

**Кадр 133**
— Озвучка: "Nobody wants to be the one to say so."
— На экране: a chain of small Scale Man figures, each looking away from the next

**Кадр 134**
— Озвучка: "Because everyone's making money."
— На экране: small green coin icons rise steadily above each figure

**Кадр 135** 🎬
— Озвучка: "Then, in 2008, it all collapses at once."
— На экране: the tall bundled-block structure cracks and crumbles across the grid floor

**Кадр 136**
— Озвучка: "Banks fail. Markets crash."
— На экране: several skyline-silhouette towers dim out one by one

**Кадр 137**
— Озвучка: "Millions lose their homes and jobs."
— На экране: the small house icons from earlier fade to grey and scatter

**Кадр 138**
— Озвучка: "The total cost to the global economy?"
— На экране: a simplified globe icon pulses with a question-mark label-callout

**Кадр 139** 🎬
— Озвучка: "Estimated at over $22 trillion."
— На экране: a massive crimson Value Block rises far above the skyline silhouette, dwarfing it

**Кадр 140**
— Озвучка: "The most expensive game of pretend in financial history."
— На экране: fade to the bundled block, now revealed hollow and empty inside

---

## 12. The Test That Went Wrong (Chernobyl, 1986)

**Кадр 141**
— Озвучка: "April 26th, 1986. Chernobyl Nuclear Power Plant, Soviet Ukraine."
— На экране: transition to a cold, stark grey industrial backdrop with a simplified reactor-building icon

**Кадр 142**
— Озвучка: "Engineers are running a late-night safety test."
— На экране: small Scale Man figures inside a simplified control-room icon, dim lighting

**Кадр 143**
— Озвучка: "To run it, they disable several of the plant's safety systems."
— На экране: a row of small safety-switch icons flip off one by one

**Кадр 144**
— Озвучка: "The test goes wrong."
— На экране: the control-panel icon flashes red

**Кадр 145** 🎬
— Озвучка: "Power surges. There's an explosion."
— На экране: a sharp burst of light bursts from the reactor-building icon, its structure fracturing

**Кадр 146**
— Озвучка: "Reactor Number 4 is destroyed."
— На экране: a label-callout marks the fractured reactor block, "Reactor 4"

**Кадр 147**
— Озвучка: "The graphite core underneath is now burning, openly, into the sky."
— На экране: a thin glowing plume rises from the fractured reactor into a dark sky

**Кадр 148**
— Озвучка: "It takes the government 36 hours to evacuate the nearby town."
— На экране: a small cluster of figures moves away from the reactor icon along a line

**Кадр 149**
— Озвучка: "It takes days for other countries to even find out."
— На экране: a simplified map shows the plume icon drifting slowly outward

**Кадр 150**
— Озвучка: "Because radiation detectors in Sweden pick it up first."
— На экране: a small alarm-icon lights up at a distant point on the map

**Кадр 151**
— Озвучка: "The long-term cost of Chernobyl? Estimated at more than $700 billion."
— На экране: a crimson Value Block labeled "$700B" rises beside the reactor icon

**Кадр 152** 🎬
— Озвучка: "An entire city remains abandoned to this day."
— На экране: pull-back reveal of a muted, empty city-skyline silhouette beside the reactor, no movement

---

## 13. The Real Mistake (Finale)

**Кадр 153** 🎬
— Озвучка: "But even $700 billion isn't the most expensive mistake being made right now."
— На экране: transition, pull back to reveal an Earth-globe icon floating alone on black

**Кадр 154**
— Озвучка: "Right now, humanity is making a mistake economists say could cost over $100 trillion."
— На экране: a massive pale Value Block outline forms around the globe, still translucent

**Кадр 155**
— Озвучка: "By the end of the century."
— На экране: a simplified timeline icon stretches far into the distance

**Кадр 156**
— Озвучка: "Burning fuel we know is warming the planet."
— На экране: small factory-chimney icons release faint rising particle trails around the globe

**Кадр 157** 🎬
— Озвучка: "Because stopping felt more expensive than continuing."
— На экране: the rising particle trails thicken slightly, a subtle red tint creeps across the globe's surface

**Кадр 158**
— Озвучка: "Nobody knows the final price."
— На экране: the translucent Value Block outline flickers, still unresolved

**Кадр 159**
— Озвучка: "Just like World War II, the bill is still being written."
— На экране: a faint label-callout with a blinking cursor sits beside the unresolved Value Block

**Кадр 160**
— Озвучка: "But here's the strange part."
— На экране: everything fades except the globe, camera holds steady, tone shifts to warm light

**Кадр 161**
— Озвучка: "Every mistake in this video — the typo, the collapsed bank, the sunken warship —"
— На экране: the grid floor returns, faint echoes of earlier Value Blocks line up in a row

**Кадр 162**
— Озвучка: "they all have one thing in common."
— На экране: a single thin connecting line draws itself through all the faint blocks

**Кадр 163** 🎬
— Озвучка: "Someone, at some point, was too afraid to say: 'wait, this might be wrong.'"
— На экране: a single Scale Man silhouette stands alone among the faint blocks, hesitating

**Кадр 164**
— Озвучка: "The most expensive mistake in history was never really about money."
— На экране: all the faint Value Blocks fade out, leaving only the Scale Man figure

**Кадр 165**
— Озвучка: "It was the fear of admitting one, before it got too big to fix."
— На экране: the Scale Man figure slowly straightens, faint warm light rising around it

**Кадр 166** 🎬
— Озвучка: "So maybe the real question isn't how expensive your next mistake could be."
— На экране: camera slowly pushes in on the Scale Man figure, plain warm background

**Кадр 167**
— Озвучка: "It's how much more expensive it gets, the longer you wait to notice it."
— На экране: final wide shot, Scale Man stands alone on the empty grid floor, soft fade to white

---

# ЧАСТЬ 3. ОЗВУЧКА (EN, чистый текст)

If you made one embarrassing mistake every single day for your entire life, you still wouldn't come close to the most expensive mistake ever made. But to find that mistake, we need to travel through a graveyard of catastrophic decisions, all starting with something you've definitely done before. You've sent a text to the wrong person. Maybe hit 'reply all' instead of just one coworker. Annoying, sure. Cost you? Your dignity — and maybe zero dollars. But somewhere out there, the exact same slip cost someone $340 million. And it happened because of a single click.

It's December 8th, 2005, on a trading floor in Tokyo. A junior trader at Mizuho Securities has one simple job today. Sell one share of a small company, priced at 610,000 yen. Instead, he types the order backwards. Sell 610,000 shares. Priced at 1 yen each. He notices instantly. He tries to cancel it. But Japan's stock exchange software has a bug. The cancel button doesn't work. The order goes through anyway. Mizuho now owes 41 times more shares than the company had ever issued. By the time the dust settles, they've lost around $340 million. One typo. One broken button. $340 million gone.

Seven years later, at Knight Capital in New York. Engineers roll out new trading software to eight servers. Seven of them update perfectly. On the eighth, old dead code — dormant for years — wakes back up. 9:30 AM. The market opens. That eighth server starts trading on its own. Buying high. Selling low. On 150 different stocks. Completely out of control. Nobody notices. Not for 45 minutes. By the time someone pulls the plug, it's too late. Knight Capital has lost $440 million. More than the entire company was worth. Gone in less time than it takes to watch this video twice.

But some of the most expensive mistakes were never about doing something wrong. They were about saying no. In 2000, a small DVD-by-mail startup called Netflix walks into Blockbuster's headquarters. They offer to sell the entire company. For $50 million. Blockbuster's CEO laughs them out of the room. Netflix is worth over a thousand times that today. Blockbuster is a single store in Oregon, kept alive as a tourist attraction. And it's not even the worst 'no' in history. In 1999, Google's founders offer to sell their search engine. To a company called Excite. Asking price: $750,000. Excite says no too. Google is worth more than the entire economy of most countries on Earth.

Some mistakes don't need malice. Just two teams using different math. In 1999, NASA sends a $327 million satellite to Mars. One engineering team calculates thruster force in pound-seconds. The imperial unit. Another team, expecting metric, reads that same number as newton-seconds. Nobody catches the difference. The spacecraft approaches Mars at the wrong angle. Dips too low into the atmosphere. And disintegrates. $327 million. Nine months of travel. Gone, because two teams never agreed on a unit of measurement.

Not every mistake needs an explosion. Sometimes all it takes is a microphone. 1991. Gerald Ratner runs the biggest jewelry chain in Britain. He's giving a speech to hundreds of business leaders. Feeling confident. Maybe a little too confident. He jokes that one of his products is, quote, 'total crap.' He says his earrings are cheaper than a prawn sandwich. And probably won't last as long either. The room laughs. The next morning, every newspaper in the country runs the quote. Customers stop buying. In days, his company loses nearly £500 million in value. His name is still used as a warning in business schools today. 'Don't do a Ratner.'

Art has its own expensive mistakes. And one of the best involves a Picasso, and an elbow. 2006. Casino owner Steve Wynn just agreed, with a handshake, to sell his Picasso. For $139 million. The most expensive art sale in history. That same week, he's showing the painting off to friends. He's telling a story. Gesturing with his hands. Standing a little too close. His elbow goes straight through the canvas. A six-inch tear, right through eighty years of art history. The sale collapses instantly. It takes years, and a full restoration, before he sells it again. This time, for $155 million. A $16 million typo. Made with an elbow.

Go back further. Stockholm, 1628. A king wants to build the most powerful warship in the world. He orders extra cannons. Extra decks. Extra everything. His shipbuilders warn him: it's too heavy on top. He doesn't listen. His name was King Gustav II Adolf. And he was not a man used to hearing 'no.' The ship launches on its maiden voyage. It sails less than a mile. A gust of wind hits it. And the most powerful warship in the world tips over. It sinks in the middle of the harbor. In front of the entire city. The cost? An estimated 5% of Sweden's entire economy that year. It stayed at the bottom of the sea for 333 years.

Now let's go to war. Because militaries make expensive mistakes too. Just with bigger price tags, and higher stakes. After World War I, France is terrified of another German invasion. So they spend billions building the most advanced defensive wall in the world. The Maginot Line. Underground bunkers. Retractable gun turrets. Air conditioning. Its own railway system. There's just one problem. The wall doesn't cover the border with Belgium. Because that stretch runs through the Ardennes forest. And French generals are certain no army could move tanks through those trees. In 1940, the German army moves tanks through those trees. They simply walk around the most expensive wall ever built. France falls in six weeks.

Fast forward to April 20th, 2010. The Gulf of Mexico. On BP's Deepwater Horizon drilling rig, warning signs are flashing. Pressure tests are coming back wrong. Workers raise concerns. Management decides the warnings aren't worth the delay. They keep drilling. The well blows out. Eleven workers die. And for 87 days, oil pours into the ocean. Non-stop. At a rate no one can fully stop. By the time it's over, the spill costs BP more than $65 billion. In cleanup, fines, and settlements. All because a handful of executives decided a delay was more expensive than the risk.

Some mistakes are so big, no single person gets the blame. Early 2000s. Banks across America hand out millions of home loans. To people who can't actually afford them. They bundle these risky loans into complex financial products. And sell them as safe investments to the entire world. Everyone up the chain knows the loans are shaky. Nobody wants to be the one to say so. Because everyone's making money. Then, in 2008, it all collapses at once. Banks fail. Markets crash. Millions lose their homes and jobs. The total cost to the global economy? Estimated at over $22 trillion. The most expensive game of pretend in financial history.

April 26th, 1986. Chernobyl Nuclear Power Plant, Soviet Ukraine. Engineers are running a late-night safety test. To run it, they disable several of the plant's safety systems. The test goes wrong. Power surges. There's an explosion. Reactor Number 4 is destroyed. The graphite core underneath is now burning, openly, into the sky. It takes the government 36 hours to evacuate the nearby town. It takes days for other countries to even find out. Because radiation detectors in Sweden pick it up first. The long-term cost of Chernobyl? Estimated at more than $700 billion. An entire city remains abandoned to this day.

But even $700 billion isn't the most expensive mistake being made right now. Right now, humanity is making a mistake economists say could cost over $100 trillion. By the end of the century. Burning fuel we know is warming the planet. Because stopping felt more expensive than continuing. Nobody knows the final price. Just like World War II, the bill is still being written. But here's the strange part. Every mistake in this video — the typo, the collapsed bank, the sunken warship — they all have one thing in common. Someone, at some point, was too afraid to say: 'wait, this might be wrong.' The most expensive mistake in history was never really about money. It was the fear of admitting one, before it got too big to fix. So maybe the real question isn't how expensive your next mistake could be. It's how much more expensive it gets, the longer you wait to notice it.

---

# ЧАСТЬ 4. ОЗВУЧКА (RU, перевод)

# САМАЯ ДОРОГАЯ ОШИБКА В ИСТОРИИ — сценарий на русском (для понимания)
Это перевод текста озвучки для ознакомления. Рабочий язык проекта остаётся английский (see most-expensive-mistake-voiceover.txt) — этот файл только чтобы понимать, о чём каждый блок.

---

Если бы вы совершали одну неловкую ошибку каждый божий день на протяжении всей жизни, вы всё равно даже близко не подошли бы к самой дорогой ошибке из когда-либо совершённых. Но чтобы найти эту ошибку, нам придётся пройти через настоящее кладбище катастрофических решений — и начнём мы с того, что вы наверняка уже делали сами. Вы отправляли сообщение не тому человеку. Может, случайно нажимали «ответить всем» вместо одного коллеги. Неприятно, конечно. Цена? Ваше достоинство — и, возможно, ноль долларов. Но где-то там точно такая же оплошность стоила одному человеку 340 миллионов долларов. И произошло это из-за одного-единственного клика.

8 декабря 2005 года, торговый зал в Токио. У младшего трейдера компании Mizuho Securities сегодня простая задача: продать одну акцию небольшой компании по цене 610 000 йен. Вместо этого он вводит заявку наоборот: продать 610 000 акций по цене 1 йена за штуку. Он замечает ошибку сразу же и пытается её отменить. Но в программном обеспечении токийской биржи есть баг — отмена не срабатывает. Заявка проходит. Теперь Mizuho должна поставить в 41 раз больше акций, чем компания вообще когда-либо выпустила. К тому моменту, когда пыль осела, компания потеряла около 340 миллионов долларов. Одна опечатка. Одна нерабочая кнопка. 340 миллионов долларов как не бывало.

Семь лет спустя, в компании Knight Capital в Нью-Йорке, инженеры выкатывают новое торговое ПО на восемь серверов. На семи из них обновление проходит идеально. На восьмом старый, мёртвый код, годами лежавший без дела, случайно оживает снова. 9:30 утра. Рынок открывается. И этот восьмой сервер начинает торговать сам по себе. Покупает дорого, продаёт дёшево, по 150 разным акциям, совершенно бесконтрольно. Никто не замечает этого целых 45 минут. К тому моменту, когда кто-то наконец выдёргивает вилку из розетки, уже поздно. Knight Capital потеряла 440 миллионов долларов. Больше, чем стоила вся компания целиком. Всё это исчезло быстрее, чем вы дважды пересмотрите это видео.

Но некоторые из самых дорогих ошибок никогда не были про то, чтобы сделать что-то не так. Они были про то, чтобы сказать «нет». В 2000 году небольшой стартап по доставке DVD по почте под названием Netflix приходит в штаб-квартиру Blockbuster. Они предлагают продать всю компанию целиком. За 50 миллионов долларов. Генеральный директор Blockbuster буквально смеётся им в лицо. Сегодня Netflix стоит более чем в тысячу раз дороже этой суммы. Blockbuster — это один-единственный магазин в штате Орегон, который держат как туристическую достопримечательность. И это даже не самое худшее «нет» в истории. В 1999 году основатели Google предлагают продать свою поисковую систему компании Excite. Цена вопроса: 750 000 долларов. Excite тоже отказывается. Google сегодня стоит больше, чем экономика большинства стран мира.

Некоторым ошибкам не нужен злой умысел. Достаточно, чтобы две команды считали по-разному. В 1999 году NASA отправляет к Марсу спутник стоимостью 327 миллионов долларов. Одна инженерная команда рассчитывает тягу двигателей в фунт-секундах — имперская единица измерения. Другая команда, ожидая метрическую систему, читает то же самое число как ньютон-секунды. Никто не замечает разницы. Аппарат подходит к Марсу под неверным углом, слишком глубоко ныряет в атмосферу — и разрушается. 327 миллионов долларов. Девять месяцев полёта. Всё исчезло, потому что две команды так и не договорились об единице измерения.

Не каждой ошибке нужен взрыв. Иногда достаточно одного микрофона. 1991 год. Джеральд Ратнер руководит крупнейшей сетью ювелирных магазинов Британии. Он выступает с речью перед сотнями бизнес-лидеров. Уверен в себе. Может, даже слишком. Он в шутку называет один из своих товаров, цитата, «полным барахлом». Говорит, что его серьги дешевле, чем сэндвич с креветками из супермаркета — и, вероятно, столько же не прослужат. Зал смеётся. На следующее утро эту цитату публикует каждая газета страны. Покупатели перестают покупать. За несколько дней его компания теряет почти 500 миллионов фунтов стерлингов в стоимости. Его имя до сих пор используют как предостережение в бизнес-школах: «не повтори судьбу Ратнера».

У искусства свои дорогие ошибки. И одна из лучших связана с картиной Пикассо и локтем. 2006 год. Казино-магнат Стив Уинн только что договорился по рукопожатию продать свою картину Пикассо за 139 миллионов долларов. Это была бы самая дорогая продажа произведения искусства в истории. На той же неделе он показывает картину друзьям у себя в кабинете. Рассказывает историю, активно жестикулирует руками. Стоит слишком близко. Его локоть проходит прямо сквозь холст. Шестидюймовый разрыв — прямо через восемьдесят лет истории искусства. Сделка срывается мгновенно. Проходят годы и полная реставрация, прежде чем он снова продаёт эту же картину — на этот раз за 155 миллионов долларов. Опечатка на 16 миллионов долларов. Сделанная локтем.

Отправимся ещё дальше назад. Стокгольм, 1628 год. Король хочет построить самый мощный военный корабль в мире. Он заказывает дополнительные пушки. Дополнительные палубы. Дополнительно всё. Кораблестроители предупреждают его: сверху слишком тяжело. Он не слушает. Его звали король Густав II Адольф, и он не был человеком, привыкшим слышать «нет». Корабль отправляется в свой первый поход. Проходит меньше мили. Порыв ветра ударяет в борт. И самый мощный военный корабль в мире переворачивается и тонет прямо посреди гавани, на глазах у всего города. Цена вопроса? По оценкам, около 5% всей экономики Швеции за тот год. Корабль пролежал на дне моря 333 года.

А теперь отправимся на войну. Потому что армии тоже совершают дорогие ошибки — просто с ещё большими ценниками и ставками. После Первой мировой войны Франция в ужасе от возможного повторного немецкого вторжения. Поэтому страна тратит миллиарды на постройку самой продвинутой оборонительной стены в мире — линии Мажино. Подземные бункеры, выдвижные орудийные башни, кондиционирование воздуха, собственная железная дорога. Есть только одна проблема. Стена не прикрывает границу с Бельгией, потому что этот участок проходит через Арденнский лес — а французские генералы убеждены, что ни одна армия никогда не сможет провести танки через эти деревья. В 1940 году немецкая армия проводит танки именно через эти деревья. Они просто обходят самую дорогую стену в истории. Франция капитулирует за шесть недель.

Перенесёмся к 20 апреля 2010 года, в Мексиканский залив. На буровой платформе BP Deepwater Horizon мигают предупреждающие сигналы. Тесты давления показывают неверные результаты. Рабочие бьют тревогу. Руководство решает, что предупреждения не стоят задержки. Бурение продолжается. Скважину прорывает. Одиннадцать рабочих погибают. И 87 дней подряд нефть непрерывно льётся в океан, с такой скоростью, что остановить это никак не получается. К тому моменту, как всё заканчивается, разлив обходится BP более чем в 65 миллиардов долларов — на очистку, штрафы и урегулирования. И всё потому, что горстка руководителей решила, что задержка обойдётся дороже, чем риск.

Некоторые ошибки настолько велики, что виноватым не оказывается никто конкретный. В начале 2000-х банки по всей Америке раздают миллионы ипотечных кредитов людям, которые на самом деле не могут их себе позволить. Эти рискованные кредиты упаковывают в сложные финансовые продукты и продают всему миру как надёжные инвестиции. Все в этой цепочке знают, что кредиты ненадёжны. Никто не хочет быть тем, кто скажет об этом вслух, потому что все на этом зарабатывают. А затем, в 2008 году, всё рушится одновременно. Банки лопаются. Рынки обваливаются. Миллионы людей теряют дома и работу. Общая стоимость для мировой экономики? По оценкам, более 22 триллионов долларов. Самая дорогая игра в притворство в финансовой истории.

26 апреля 1986 года. Чернобыльская атомная электростанция, советская Украина. Инженеры проводят ночные испытания безопасности. Чтобы провести их, приходится отключить несколько систем безопасности станции. Испытание идёт не по плану. Скачок мощности. Взрыв. Реактор номер четыре разрушен, и графитовая активная зона под ним теперь открыто горит прямо в небо. Правительству требуется 36 часов, чтобы эвакуировать соседний город. Другим странам требуются дни, чтобы вообще об этом узнать — потому что первыми это фиксируют датчики радиации в Швеции. Долгосрочный ущерб от Чернобыля? По оценкам, более 700 миллиардов долларов. Целый город до сих пор остаётся заброшенным.

Но даже 700 миллиардов долларов — не самая дорогая ошибка, которая совершается прямо сейчас. Прямо сейчас человечество совершает ошибку, которая, по оценкам экономистов, может стоить более 100 триллионов долларов к концу века: мы сжигаем топливо, зная, что оно нагревает планету, потому что остановиться казалось дороже, чем продолжать. Никто не знает итоговую цену. Как и со Второй мировой войной, счёт всё ещё пишется. Но вот что странно. Каждая ошибка в этом видео — опечатка, рухнувший банк, затонувший корабль — у всех у них есть одна общая черта. В какой-то момент кто-то слишком боялся сказать: «подожди, кажется, здесь что-то не так». Самая дорогая ошибка в истории на самом деле никогда не была про деньги. Она была про страх признать ошибку, пока та не стала слишком большой, чтобы её исправить. Так что, может быть, настоящий вопрос не в том, насколько дорогой окажется ваша следующая ошибка. А в том, насколько дороже она станет, чем дольше вы будете тянуть с тем, чтобы её заметить.

---

# ЧАСТЬ 5. ПРОМТЫ НА КАРТИНКИ (кадры 1–34)

# IMAGE PROMPTS — The Most Expensive Mistake in History
One prompt per shot number, matches the script. Universal wording (Midjourney / Flux / DALL·E / Sora / Ideogram). Style block baked into every prompt verbatim. Each prompt is in its own copy-ready block.

---

## Shots 1–17

**Prompt 1**
```
A small simplified 3D cartoon human figure with rounded soft features, no visible facial detail, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes, low-poly minimal style, standing alone at the center of an empty void, calm neutral pose, single overhead spotlight illuminating the figure, nothing else visible in the scene, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 2**
```
A small simplified 3D cartoon human figure with rounded soft features, no visible facial detail, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes, low-poly minimal style, standing beside a clean 3D rectangular block, flat solid deep red color, bold sans-serif dollar amount floating above it in matching or white text, the block already towering several times taller than the figure, single overhead spotlight, nothing else in the scene, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 3**
```
Wide pulled-back view of a light gray-white perspective grid floor extending to the horizon under a plain pale sky-blue gradient, a long row of dim silhouetted rectangular value blocks of varying heights fading into the distant haze, moody dramatic lighting, sense of scale and mystery, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 4**
```
Extreme close-up of a simple minimalist 3D smartphone icon floating alone against a plain black background, screen glowing softly, no other objects in frame, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 5**
```
Close-up of a minimalist 3D smartphone screen showing a simple speech-bubble icon with a bold red X mark over a small contact-avatar icon, indicating a message sent to the wrong person, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 6**
```
A single simple envelope icon at the center exploding outward into dozens of duplicate envelope icons flying in all directions across a plain black background, sense of chaotic multiplication, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 7**
```
A small simplified 3D cartoon human figure with rounded soft features, no visible facial detail, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes, low-poly minimal style, one hand raised to cover its face in a gesture of embarrassment, a thin white pointer line connecting a small bold sans-serif text label reading "$0" to the figure, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 8**
```
A clean 3D rectangular block, flat solid deep crimson color, growing into a massive glowing tower that fills most of the frame, bold sans-serif dollar amount floating above it in matching or white text reading "$340M", dramatic upward camera angle emphasizing scale, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 9**
```
Extreme close-up of a simple minimalist white cursor-arrow icon in the act of clicking, a small bright spark of light bursting at the click point, plain black background, nothing else in frame, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 10**
```
A minimalist 3D trading-floor set viewed from a wide angle, rows of simple geometric desks each with a glowing rectangular monitor screen, empty of any crowd, plain black background, moody blue-toned lighting, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 11**
```
A small simplified 3D cartoon human figure with rounded soft features, no visible facial detail, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes, low-poly minimal style, seated at a simple desk facing a glowing rectangular monitor screen, focused posture, plain black background, single spotlight, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 12**
```
Close-up of a glowing rectangular monitor screen displaying clean bold sans-serif text reading "1 share / ¥610,000", a thin white pointer line connecting the label to a small stock-order icon beside it, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 13**
```
Close-up of simplified low-poly 3D hands typing on a minimalist keyboard in front of a glowing monitor screen, plain black background, focused framing on the hands and keys, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 14**
```
Close-up of a glowing rectangular monitor screen displaying clean bold sans-serif text reading "610,000 shares / ¥1", a sudden red flash effect washing across the screen to signal an error, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 15**
```
A small simplified 3D cartoon human figure with rounded soft features, no visible facial detail, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes, low-poly minimal style, reaching one hand urgently toward a large glowing red button labeled "CANCEL" in bold sans-serif text, plain black background, tense framing, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 16**
```
Close-up of a large red button labeled "CANCEL" in bold sans-serif text, flickering with a small triangular error-warning symbol overlaid on top of it, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 17**
```
Close-up of a large button labeled "CANCEL" in bold sans-serif text, now greyed out and inactive, a bold red X mark stamped directly over it, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

---

## Shots 18–34

**Prompt 18**
```
A large bold green checkmark icon stamping down onto a glowing rectangular monitor screen with strong impact, the screen flashing bright white at the moment of contact, plain black background, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 19**
```
A single small simplified 3D building-block icon at the center, surrounded by 41 identical duplicate building-block icons multiplying and spreading outward in a radial pattern, plain black background, sense of overwhelming multiplication, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 20**
```
A clean 3D rectangular block, flat solid crimson color, rising rapidly upward on a light gray-white perspective grid floor extending to the horizon under a plain pale sky-blue gradient, bold sans-serif dollar amount floating above it in glowing text reading "$340M", dramatic low camera angle, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 21**
```
Three small minimalist icons arranged in a horizontal row on a plain black background — a simple keyboard icon, a cracked button icon, and a dollar-sign icon — evenly spaced, soft fade at the edges, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 22**
```
A minimalist flat silhouette of the New York City skyline in the distance, rendered as simple dark geometric shapes against a plain black background, single dramatic spotlight from above, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 23**
```
A row of eight simplified rectangular server-block icons standing upright on a light gray-white perspective grid floor, each glowing softly as if powering on in sequence, plain black background beyond the floor, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 24**
```
Seven simplified rectangular server-block icons in a row, each glowing solid green with a small bold checkmark icon above it, one server-block position visibly empty or different at the end of the row, grid floor, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 25**
```
A single simplified rectangular server-block icon flickering with a red glow, a faint translucent ghost-like code symbol of angle brackets rising out of it like smoke, plain black background, ominous mood, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 26**
```
A large clean minimalist clock face showing the time 9:30, a small bell icon above it with subtle motion lines indicating ringing, plain black background, centered composition, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 27**
```
A single simplified rectangular server-block icon glowing pulsing red, thin jagged glowing lines shooting outward from it in erratic random directions, plain black background, sense of chaos, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 28**
```
Dozens of small rectangular value-tick icons scattered across the frame, flashing chaotically between red and green, plain black background, sense of frantic uncontrolled activity, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 29**
```
Wide shot of a minimalist 3D trading-floor set, rows of empty desks with dark monitors, a single small rectangular server-block glowing red and pulsing alone in the distance, plain black background, eerie stillness, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 30**
```
A giant clean minimalist stopwatch icon with its hands spinning rapidly, a red glow pulsing around its outer edge, plain black background, centered composition, sense of urgency, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 31**
```
A small simplified 3D cartoon human figure with rounded soft features, no visible facial detail, short dark hair, red long-sleeve shirt, dark blue jeans, brown shoes, low-poly minimal style, lunging forward with an outstretched hand toward a large red power-switch icon, plain black background, dynamic urgent pose, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 32**
```
A clean 3D rectangular block, flat solid crimson color, towering tall on a light gray-white perspective grid floor extending to the horizon under a plain pale sky-blue gradient, bold sans-serif dollar amount floating above it in glowing text reading "$440M", clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 33**
```
A shorter clean 3D rectangular block, flat solid green color, positioned beside a much taller crimson value block, the green block visibly cracking and crumbling into fragments, grid floor, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```

**Prompt 34**
```
A simple minimalist horizontal progress-bar icon rapidly draining from full to empty, plain black background, centered composition, soft fade at the edges, clean minimalist 3D CGI infographic render, smooth studio lighting with soft radial spotlight and vignette, plain seamless black or white background, bold flat saturated colors (money green for lower values, crimson-to-pink gradient for higher values), oversized bold sans-serif label text in white or glowing green with thin pointer lines to objects, dramatic soft floor shadows, clean corporate data-visualization aesthetic, 16:9 horizontal composition, centered subject, plenty of white negative space
```
