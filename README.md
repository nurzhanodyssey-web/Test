# Clean The Giant Robot (Roblox)

Кооперативная игра на 1–4 игрока: убежать от чудовища, отмыть и починить спящего гиганта,
разбудить его, залезть внутрь и победить чудовище.

## Как идёт игра

1. **Лобби.** Заброшенная улица в тумане, в конце стоит спящий гигант. На асфальте шесть бетонных квадратов:
   встаёшь на свободный, над ним загорается фонарь, выбираешь число игроков и сложность, остальные заходят
   в квадрат, идёт отсчёт, и команду переносит в свой закрытый сервер. Можно и без квадрата: ALL PARTIES → START NOW.
2. **Погоня.** Кат-сцена, потом бег по улице до ворот. У каждой сложности своё чудовище:
   Ржавая Мать (NORMAL), Фонарщик (HARD), Уборщик (NIGHTMARE).
3. **Чистка.** Гигант разбит на плиты, плита стирается от грязной до чистой. Пыль копится в баке, полный бак
   продаёшь на станции у подъёмника. 8 зон по очереди, у каждой свой подъёмник: зона готова, он уезжает.
   Отмыл зону до конца, дальше ремонт: шестерня в колено, реактор в грудь, мозг.
4. **Подготовка и бой.** Гигант просыпается, 30 секунд на его улучшения. Потом игроки садятся в его голову и
   управляют им от первого лица: шаг, удар, блок, лазер.
5. **Награда.** Шестерёнки и опыт сохраняются навсегда: мастерская, уровни, цели, подарок дня, следы, 3 сложности.

## Структура

| Путь | Что там |
|---|---|
| `default.project.json` | Дерево игры для Rojo |
| `src/shared/Config.luau` | Весь баланс: инструменты, улучшения, мастерская, зоны, бой, награды |
| `src/shared/GiantDef.luau`, `Monsters.luau`, `Rig.luau` | Гигант и три чудовища: детали, суставы, позы |
| `src/shared/DirtGen.luau`, `DirtData.luau` | Пятна грязи (`DirtData` создаёт `tools/bake_dirt.luau`) |
| `src/shared/Products.luau` | Всё, что продаётся за робуксы. `id = 0`: предмет ещё не создан, в магазине написано SOON |
| `src/server/Main.server.luau` | Решает, лобби это или мир |
| `src/server/LobbyServer.luau`, `LobbyBuilder.luau` | Лобби: квадраты, команды, карта |
| `src/server/Teleports.luau` | Отправляет команду в её собственный мир и обратно в лобби |
| `src/server/WorldServer.luau`, `WorldBuilder.luau`, `Lifts.luau` | Мир: все этапы, карта, подъёмники |
| `src/server/DataService.luau`, `Meta.luau`, `Store.luau` | Сохранения, мастерская и цели, покупки |
| `src/client/Cockpit.luau` | Кабина в голове гиганта: камера, кнопки, эффекты боя |
| `src/client/` | Интерфейс, управление, эффекты, звуки, кат-сцены, движение роботов |
| `src/first/` | Экран загрузки (`FaceData` создаёт `tools/bake_face.luau`) |
| `promo/` | Иконка, картинки страницы, картинки магазина, тексты, ролик. `next-steps.md`: что может сделать только хозяин игры |
| `tools/` | Публикация, создание товаров, проверки без Studio, просмотр сцен |
| `preview/`, `concepts/` | Страницы прошлых версий, для истории |

## Сборка и публикация

Нужен [Rojo](https://rojo.space). Roblox Studio не нужна.

```bash
rojo build -o build/CleanTheRobot.rbxlx      # файл места
tools/publish.sh                             # собрать и опубликовать (ключ в ROBLOX_API_KEY)
```

Прошлую версию можно вернуть на create.roblox.com: игра → Places → Version History.

## Страница игры

`tools/update-page.ps1` показывает, что изменится на странице: название и описание из `promo/description.md`, иконка,
пять картинок, размер сервера. С ключом `-Apply` меняет страницу и потом проверяет, что всё встало на место.
Ключу нужны права `universe.place:read`, `universe.place:write`, `asset:read`, `asset:write`.

Иконку, картинки страницы и картинки товаров рисует `tools/view/promo.js` из настоящих моделей игры:

```bash
lune run tools/view/promo                    # гигант, чудовища, подъёмники, город
lune run tools/view/export lobby             # улица лобби
lune run tools/view/server                   # и открыть http://localhost:8123/promo.html
```

В консоли браузера: `await make('clean', 'jpg')` (ещё `run`, `three`, `fight`, `friends`, `icon` и товары, например `VIP`).
Готовый файл появится в `build/view/`. Страницу игры видят все, поэтому у чудовищ на картинках нет швов и потёков.

## Товары за робуксы

`tools/create-products.ps1` показывает, какие товары и по какой цене появятся. С ключом `-Create` создаёт их
и сам вписывает номера в `Products.luau`, после этого игру надо опубликовать ещё раз.
Ключу нужны права `game-pass:read`, `game-pass:write`, `developer-product:read`, `developer-product:write`.
Ссылка, которая создаёт ключ сразу со всеми правами, есть в `promo/next-steps.md`.

## Ролик для страницы игры

Roblox принимает только настоящую съёмку из игры, поэтому трейлер встроен в неё (`src/client/Trailer.luau`).
Владелец игры открывает в лобби SETTINGS → «Трейлер» → СНЯТЬ и нажимает «ЗАПИСАТЬ»: камера сама
показывает 12 сцен за 28 секунд, а Roblox записывает видео. Другим игрокам эта строка не видна.

`promo/trailer-preview.mp4` — трейлер прошлой версии, нарисованный без Roblox: в нём ещё прежний робот и прежний враг.
На страницу игры его ставить нельзя, это не съёмка. Как собрать его заново (около часа на слабом компьютере):

```bash
lune run tools/view/film                     # проиграть трейлер и записать, что где стоит в каждом кадре
lune run tools/view/promo                    # модели инструментов
lune run tools/view/server                   # и открыть http://localhost:8123/film.html
```

В консоли браузера: `await open(1920, 1080); await shootAll(1, 840)` рисует кадры,
`await film('trailer.mp4', await soundtrack())` делает музыку и собирает видео в `build/view/`.

## Проверки без Studio

Игра запускается на маленькой копии Roblox (`tools/test/mock.luau`) в [Lune](https://lune-org.github.io/docs).
Копия знает настоящие классы и свойства Roblox, но физику, графику и телепорт не проверяет.

```bash
lune run tools/test/lobby                    # квадраты, команды, отправка в мир
lune run tools/test/world 3 win              # сервер мира: 3 игрока, победа (ещё: 1 lose, 2 hard)
lune run tools/test/client world touch       # весь мир глазами игрока с телефоном
lune run tools/test/client world friend      # то же вдвоём (ещё: friend leave, друг уходит на середине)
lune run tools/test/client world stuck       # моторы подъёмников не работают, а игра всё равно проходится
lune run tools/test/client lobby
lune run tools/test/teleport                 # команда попадает на один сервер, даже если Roblox ошибся
lune run tools/test/store                    # покупки за робуксы: каждый товар, повторный чек, возвращение в игру
lune run tools/test/world 1 win buy          # товары, которые действуют внутри мира
lune run tools/test/save                     # прогресс записан, даже если сервер сразу закрылся
lune run tools/test/trailer                  # режим съёмки
lune run tools/test/path                     # до каждого пятна грязи можно дотянуться
lune run tools/bake_dirt check               # пятна совпадают с роботом
lune run tools/test/api                      # всё, чем пользуется игра, есть в сегодняшней версии Roblox (нужен интернет)
```

Картинки сцен: `lune run tools/test/client world shot=Boss+20:fight`, потом `lune run tools/view/server`
и открыть `http://localhost:8123/?scene=fight`.
