---
name: vectorcraft
description: Профессиональный векторный дизайн в VectorCraft 0.26 через MCP — постеры, логотипы и айдентика, иконки, иллюстрации, инфографика, паттерны, типографика, градиенты и live-эффекты, трассировка растра, перекраска, экспорт в SVG/PDF/PNG/AI/EPS и живое управление окном приложения. Используй, когда нужно нарисовать, сверстать, отредактировать, перекрасить, довести до вкуса или экспортировать дизайн в VectorCraft, а также для любых творческих задач «сделай красиво» без готового макета. | Vector design in VectorCraft 0.26 through MCP (posters, logos, icons, illustration, infographics, patterns, type, effects, tracing, recolour, export, live window control).
---

# VectorCraft — студия векторного дизайна через MCP

**VectorCraft 0.26.0** — профессиональный векторный редактор (аналог Illustrator) с движком в
`vectorcraft-cli`. MCP-сервер `vectorcraft-cli mcp` даёт 34 инструмента и доступ ко всей библиотеке команд
движка (**1 719 команд в 84 пространствах имён**, 134 live-эффекта, 36 читаемых / 24 записываемых формата,
167 локальных шрифтов). Этого достаточно, чтобы сделать постер, фирменный стиль, иконки, иллюстрацию,
инфографику, упаковку или паттерн — и отдать их в SVG, PDF, PNG, AI, EPS и `.vectorcraft`.

> English version: [SKILL.en.md](SKILL.en.md). Эта русская версия — каноническая и более подробная.

**Главный принцип скилла:** сначала идея и арт-направление, потом — *меньше, но лучше*, и каждый
значимый шаг заканчивается **взглядом на результат** (`render_preview`), критикой и правкой. Команды —
это руки; вкус и процесс — в `references/design-craft.md` и `references/workflows.md`.

---

## 1. Быстрый старт (первый рабочий цикл)

```
1. Проверить инструменты:            command_list {filter:"file.new", brief:true}
2. Создать документ:                 command_run {id:"file.new", params:{width:1080,height:1350,units:"Pixels",colorMode:"rgb",name:"Poster"}}
3. Рисовать:                         draw_shape / draw_path / add_text / command_batch
4. Смотреть:                         render_preview {max_side:900}   ← вернуть картинку и разобрать её глазами
5. Проверить и сохранить:            doc_inspect, document.preflight, save_file {path}, export {path, format}
```

Мини-пример (фон + фигура + заголовок + экспорт) — проверено на 0.26:

```
command_run {id:"file.new", params:{width:800, height:600, units:"Pixels", name:"First"}}
draw_shape  {shape:"rectangle", x:0, y:0, width:800, height:600, stroke:"none", name:"Field",
             fill:{gradient:{kind:"linear", start:[0,0], end:[0,600],
                   stops:[{offset:0, color:"#0E1726"}, {offset:1, color:"#1E2A52"}]}}}
draw_shape  {shape:"ellipse", x:470, y:140, width:220, height:220, fill:"#FFD166", stroke:"none", name:"Sun"}
add_text    {text:"VECTORCRAFT", x:56, y:470, font:"Montserrat", size:84, color:"#F7F3EA"}   → {id:4}
command_run {id:"text.setStyle", params:{ids:[4], style:"Black", tracking:-20}}
render_preview {max_side:800}          → смотрим PNG; при необходимости правим
export {path:"out/first.png", format:"png", scale:1}
export {path:"out/first.svg", format:"svg", outlineText:true}
save_file {path:"out/first.vectorcraft", preview:true}
```

**Правила, которые спасают от 90 % ошибок:**

- **Всегда указывай и `fill`, и `stroke`** у `draw_shape`/`draw_path`: пропущенное поле наследует белый фон
  и чёрную обводку 1 pt. Для чистой заливки — `stroke:"none"`.
- **Координаты — в пунктах (pt), ось Y вниз, (0,0) — левый верхний угол первой артборда.** Новый документ по
  умолчанию 612×792 pt. Градиенты задаются в тех же документных координатах.
- **Передавай `ids` явно** в командах объекта (`object.setProps`, `paint.setFill`, `object.group`,
  `object.align`, `apply_effect {ids}`): без них команда действует на текущее выделение.
- **`render_preview` после каждого значимого этапа** — и действительно смотри на картинку. Без взгляда
  нет дизайна.
- **`draw_shape`, `draw_path`, `add_text`, `set_paint`, `apply_effect` — это MCP-инструменты, а не id команд.**
  В `command_run` им соответствуют `shape.*`, `text.create`, `effect.apply` и т. д.

---

## 2. Как устроен VectorCraft (ментальная модель)

| Понятие | Суть |
|---|---|
| **Документ** | Один активный документ в сессии. Несколько артбордов — в одном документе, в общей системе координат (`doc_inspect.artboards` → `{index, name, x, y, width, height}`). |
| **Сессия** | Headless-документ живёт в памяти MCP-сервера. Упал/перезапустился сервер — документ исчез. Сохраняй контрольные точки (`save_file`), восстанавливай `open_file`. |
| **Слои** | `layer.new`, `layer.setCurrent`, `layer.setProps`, `layer.move`. Новые объекты попадают в текущий слой. Называй слои по этапам: `bg → shapes → atmosphere → subject → type → accents`. |
| **Объекты** | У каждого `id`, `name`, геометрия и оформление (заливка, обводка, прозрачность, live-эффекты). `object.setProps`, `transform`, `set_paint`, `apply_effect` меняют их на месте. |
| **Команды** | Вся функциональность меню/панелей — команды движка с id вида `namespace.command` (1 719 шт.). 554 из них — UI-only (`ui:true`), работают только с открытым окном. |
| **Live-эффекты** | Неразрушающие элементы оформления (тени, размытия, warp, 3D, зерно…). Живут в стеке оформления объекта, редактируются через `effect.list/setParams/remove`, запекаются `object.expand`. |
| **Текст** | Point type (x,y — базовая линия), area type (`width`+`height`, перенос и `fit`), type on path (`path` + `mode:"onPath"`). Стили — `text.setStyle` / `text.setFormat`. |
| **Цвет** | Заливка/обводка: hex `#rrggbb`, RGB 0..1, CMYK, gray, Lab, глобальные/spot-свотчи, градиенты 6 видов, паттерны. `opacity` объектов в инструментах — 0–100 %, в `doc_inspect` — доля 0–1 и `opacityPct` 0–100. |

**Два режима MCP-сервера** (подробно — [references/live-app.md](references/live-app.md)):

- **Живое окно** (по умолчанию, если человек включил *Preferences › AI Integrations › Let AI agents use this
  window* + *Allow Agent Control*): все вызовы идут в открытое приложение — пользователь видит, как рисуется
  дизайн; доступны UI-инструменты; файлы агента — только в **agent folders** (`agent_folders {}`).
- **Headless** (AI-интеграции выключены, или `--headless`, или заданы automation roots): приватный движок
  в процессе, CPU-рендер, без окна и UI-инструментов. Полный движок; файлы — везде (или в пределах
  `--automation-read-root` / `--automation-write-root`).

Лаунчер скилла `scripts/mcp-connect.py` по умолчанию запускает **обычный `mcp`** (сам выбирает окно/headless).
Принудительно headless: переменная `VECTORCRAFT_MCP_MODE=headless`. Поведение при закрытом приложении:
`VECTORCRAFT_MCP_WHEN_CLOSED=launch|headless|error`. Устаревший `--connect host:port` не используется.

---

## 3. Инструменты MCP (34)

| Группа | Инструменты | Назначение |
|---|---|---|
| **Команды** | `command_list` (`list_commands`), `command_run` (`run_command`), `command_batch`, `invoke_menu` | Поиск и запуск любых из 1 719 команд; пакет до 256 шагов; вызов пунктов меню по id. |
| **Рисование** | `draw_shape`, `draw_path`, `add_text`, `set_paint`, `transform`, `apply_effect`, `pathfinder`, `create_graph`, `text_wrap` | Живые фигуры, пути (точки/Безье/SVG `d`), текст, краска, трансформации, live-эффекты, булевы операции (разрушающие), графики, обтекание текстом. |
| **Осмотр и взгляд** | `doc_inspect` (`inspect_document`), `render_preview`, `screenshot`, `ui_inspect`, `ui_screenshot` | Дерево слоёв/границы/история; PNG-превью артборда (без изменения документа); снимок живого окна. |
| **Файлы** | `open_file`, `save_file`, `export`, `agent_folders` | Открытие/сохранение/экспорт в 24 формата; папки агента в живом режиме. |
| **UI (живое окно)** | `select_tool`, `pointer_gesture`, `press_key`, `type_text`, `answer_dialog`, `open_panel` | Управление как мышью/клавиатурой: инструменты, жесты, клавиши, диалоги, панели. |
| **История** | `undo`, `redo` | Отмена/повтор последнего шага. |

- Алиасы: `command_run`/`run_command`, `command_list`/`list_commands`, `doc_inspect`/`inspect_document`,
  `ui_inspect`/`inspect_ui`, `ui_screenshot`/`screenshot {window:true}`.
- Полные схемы аргументов — [references/mcp-tools.md](references/mcp-tools.md).
- `command_batch`: шаги `{id, params}`; `id` — id команды **или** `draw_shape`/`draw_path`; `atomic:true` +
  `label` объединяют в один шаг Undo; ссылки `"$N.path"` / `"$last.path"` подставляют поле из результата
  шага N; останов на первой ошибке по умолчанию; максимум 256 шагов.

**Ключевые команды по пространствам имён** (полный индекс — [references/commands-index.md](references/commands-index.md)):

| Задача | Команды |
|---|---|
| Документ | `file.new`, `file.open`, `document.setup` (bleed/units), `document.formats`, `document.export`, `document.save`, `document.info`, `document.preflight`, `document.find`, `document.node`, `document.rasterEffectsSettings` |
| Артборды | `artboard.new`, `artboard.setProps`, `artboard.duplicate`, `artboard.delete`, `artboard.fitToArt`, `artboard.fitToSelection` |
| Слои | `layer.new`, `layer.setCurrent`, `layer.setProps`, `layer.move`, `layer.duplicate`, `layer.delete`, `layer.clippingMask.toggle` |
| Объекты | `object.setProps`, `object.group`/`ungroup`, `object.align`, `object.distribute`, `object.distributeSpacing`, `object.arrange.*`, `object.lock/hide`, `object.clippingMask.make/release`, `object.compoundPath.make`, `object.compoundShape.make`, `object.expand`, `object.expandShape`, `object.pattern.make` |
| Краска | `paint.setFill`, `paint.setStroke`, `paint.editGradient`, `paint.setGradientGeom`, `stroke.set` (`startArrow`/`endArrow`: `Arrow`, `Triangle`, `Circle`, …), `swatch.new/edit/list/delete` |
| Текст | `text.create`, `text.createInPath`, `text.setStyle`, `text.setFormat`, `text.fontList`, `text.spelling.check`, `text.missingFonts`, `text.replaceFont`, `type.createOutlines`, `document.fontCoverage` |
| Эффекты | `effect.list`, `effect.apply`, `effect.setParams`, `effect.remove`, `effect.duplicate`, `effect.move`, `effect.expandAppearance`; каталог — `apply_effect {}` |
| Трассировка/перекраска | `imageTrace.make/makeAndExpand/presets`, `color.used`, `recolor.apply/colors/pickTheme/reduce`, `file.place` |
| Графики | `graph.create`, `graph.setData`, `graph.setType`, `graph.design`, `graph.marker` |
| Выделение | `select.add {ids}`, `select.none`, `select.all`, `select.byNote`, `select.color`, `select.same.*` |
| UI (окно) | `view.fitArtboard/zoomIn/zoomOut/outline/preview`, `open_panel` (панели `layers`, `swatches`, `align`, `pathfinder`, `transform`…), `window.*` |

---

## 4. Творческий протокол «Студия»

Полный свод правил ремесла — [references/design-craft.md](references/design-craft.md). Здесь — рабочий цикл.

### Фаза 0 · Бриф и арт-направление (манифест)

Прежде чем рисовать, сформулируй за 4–6 предложений: **суть и обещание** (что за работа, для кого, что
зритель должен почувствовать за 3 секунды), **концептуальный крючок** (одна идея/метафора), **визуальную
систему** (палитра с hex, пара шрифтов, язык форм, текстура, сетка), **north star** (конкретный ориентир
качества) и **сознательные ограничения** (что не используем). Это то, что отличает авторскую работу от
«ИИ-слопа».

- **Литеральный бриф** (формат, тексты, размеры заданы) → сразу к ремеслу.
- **Открытый творческий бриф** («сделай красиво», «постер для моего мира») → **6 быстрых кандидатов** на
  одном документе (по артборду на идею, уровень блокинга) → рендер листа → **3 сильнейших** → разработка →
  **1 герой** (+ варианты). См. [references/workflows.md](references/workflows.md) W1/W2.
- **Вопросы пользователю** — только если ответ меняет результат и его нельзя вывести из брифа (цвета
  бренда, обязательный текст, размеры, язык, формат). Всё остальное — решай сам как дизайнер; предположение
  озвучь одной строкой и продолжай.

### Фаза 1 · План

Формат и артборды (см. таблицу размеров в [references/cookbook.md](references/cookbook.md) §1), сетка и поля
(6–8 % короткой стороны для постера/соцсетей), палитра (3 главных + акцент), шрифты (проверить
`text.fontList {}` и стили `text.fontList {family}`!), стек слоёв, дизайн-токены (палитра, шкала кеглей,
шаги отступов, радиусы). Токены сразу заводи глобальными свотчами и константами в скрипте.

### Фаза 2 · Блокинг (крупные массы)

Фон/градиент → большие формы и силуэты → тональные планы (дальний светлее и воздушнее, передний темнее) →
фокусный объект. В этой фазе не должно быть больше 3–5 цветов и никакой мелкой детализации. Проверь
иерархию на превью `max_side: 200` — читается ли композиция в миниатюре.

### Фаза 3 · Детализация

Атмосфера (свечения, размытые ленты, звёзды/пыль, тени), типографика по ролям (eyebrow → заголовок → дек →
мета), акцентная графика (линии, точки, паттерн), одна текстура. Много мелких объектов — одним
`command_batch` (`atomic:true, label`). Называй объекты через `name`, группируй осмысленно.

### Фаза 4 · Взгляд и критика (обязательный цикл)

`render_preview {max_side: 900}` + миниатюра `max_side: 200` → оцени по рубрике (1–5):

| Критерий | Вопрос |
|---|---|
| **Иерархия** ★ | За 2 секунды видно главное → второстепенное → детали? В миниатюре читается? |
| **Соответствие брифу** ★ | Всё обязательное на месте, формат и тон соблюдены? |
| **Композиция** | Баланс, поля, выравнивание, негативное пространство? Ничего не сталкивается и не прижато к краю? |
| **Контраст** | Текст читается на любом фоне? Пятна света/тени различимы при прищуре? |
| **Цвет** | Гармония, 60-30-10, акцент дозирован? Нет грязных и «мёртвых» зон градиента? |
| **Типографика** | Лица и роли выдержаны, трекинг/интерлиньяж, нет переносов-сирот и переполнения? |
| **Ремесло** | Единые радиусы/обводки/отступы, чистые стыки, выравнивание по сетке, нет лишних узлов? |
| **Оригинальность** | Есть ли один запоминающийся ход, а не шаблон? |
| **Сдержанность** | Что можно убрать? (Последний проход — **вычитание**, а не добавление.) |

Правь **самый слабый критерий первым**, по одному осмысленному изменению за раунд, затем снова рендерь.
Для логотипов — отдельный цикл: чёрно-белый вариант, 16 px, один цвет, инверсия, «прищур», зеркало, полка
конкурентов; минимум 2 раунда (см. `design-craft.md` §9 и `workflows.md` W2). Не отдавай первый рендер
геройской работы.

### Фаза 5 · Шлифовка

Оптические поправки (`transform {dx,dy}`), выравнивание (`object.align`, `object.distributeSpacing`),
трекинг заголовка, чистка слоёв и имён, удаление лишнего. Финальный проход — **вычитание**: убрать самый
слабый элемент, приглушить конкурирующий цвет, выровнять ось.

### Фаза 6 · Проверка (гейты)

- `doc_inspect {ids}` — границы текста внутри полей, ничего не вылезает; `overflow` у area-текста.
- `document.preflight {output:"screen"|"pdf"|"print", minPpi}` — шрифты, ссылки, разрешение растровых
  эффектов, переполнение текста; для печати — `minPpi:300`.
- `text.spelling.check {}` — опечатки (бренды игнорируй); `document.fontCoverage` — нелатинские символы.
- `export` не вернул `warnings` (предупреждения = ошибки, которые надо исправить).
- Контраст текста/фона — глазами по превью (тёмная подложка/тень при необходимости).

### Фаза 7 · Сдача

`save_file` (нативный `.vectorcraft`, `preview:true`) → экспортный набор (`export` PNG 1×/2×, SVG с
`outlineText:true` для логотипов, PDF по артбордам, JPEG с `quality`) → короткий отчёт пользователю: идея в
1–2 строках, пути к файлам, шрифты/цвета, что можно поправить дальше.

---

## 5. Дизайн-ремесло: выжимка

Подробно с палитрами, стилями и рубрикой — [references/design-craft.md](references/design-craft.md).

- **Композиция.** Один фокус (60 % внимания), вторичный уровень (30 %), детали (10 %). Одна ось
  выравнивания. Поля и негативное пространство — элемент дизайна. Асимметрия уравновешена контрвесом.
  Слои глубины: фон → средний план → объект → атмосфера → текст. Экстремальный контраст масштабов (большое —
  действительно большое). Сетка 8 pt, затем оптические поправки.
- **Цвет.** Сначала светлотные массы (прищур), потом оттенок. 60-30-10. Тёмные сцены — не `#000000`, а
  глубокий оттенок с подъёмом светлоты и насыщенности к источнику света. Градиент-атмосфера: 3–5 стопов
  близких оттенков; лента-сияние: градиент с прозрачными концами + `blur.gaussian`; ореол: радиальный
  градиент с альфой. Акцент — один и дозированно. Контраст текста ≥ 4.5:1, крупного ≥ 3:1. Готовые палитры
  (Aurora night, Warm editorial, Botanical calm, Luxury noir, Risograph, Cyber neon и др.) — в `design-craft.md` §3.
- **Типографика.** Роли: eyebrow (all caps, трекинг +150…+300) → заголовок (огромный, трекинг −10…−40) →
  дек/подзаголовок (+40…+120) → тело (0, интерлиньяж 1.35–1.5) → мета (+60…+200). Два семейства максимум +
  моноширинный. Избегай «дефолтного» вида (Arial Regular среднего размера). `add_text` создаёт Regular —
  вес и трекинг задавай `text.setStyle`. Для логотипов в SVG — `outlineText:true` или `type.createOutlines`.
- **Стили** (выбери один и следуй ему во всём): Swiss/International, Minimal luxury, Neo-geo/Bauhaus,
  Brutalist, Retro futurism, Art Deco, Risograph, Japanese minimal, Psychedelic 70s, Technical/data, Organic,
  Flat illustration, Isometric/3D, Cyberpunk/neon, Y2K/acid, Cut-paper, Monoline luxury — рецепты в
  `design-craft.md` §6.
- **Логотипы.** Бриф → клише категории (чего избегаем) + карта слов → 8–12 однострочных концепций → 3
  концепции **чёрным на белом** на отдельных артбордах → цикл тестов (16 px, 1 цвет, инверсия, прищур,
  зеркало, полка) и оптические правки ≥ 2 раунда → **чекпойнт: показать 3 концепции с рекомендацией и
  остановиться до выбора** → выбранный знак: цвет, горизонтальная/вертикальная сборка, фавикон, гайд.
- **Иконки.** Сетка 24×24, живая зона 20×20 (отступ 2 pt), единая обводка (2 pt, round) или единая заливка,
  общий радиус, оптические вылеты окружностей; 3 шаблонных иконки вручную, остальные пакетом; контактный
  лист и проверка на 16 px.
- **Данные и схемы.** Одно сообщение на график (заголовок-инсайт), меньше «чернил», подписи прямо на
  данных, один акцент. `create_graph` для настоящих графиков (`column, bar, line, area, scatter, pie, radar`),
  диаграммы — из фигур, линий со стрелками (`stroke.set`) и выравнивания.

---

## 6. Рабочие процессы

Полные пошаговые плейбуки с проверенными командами — [references/workflows.md](references/workflows.md).

| # | Сценарий | Ключевые шаги |
|---|---|---|
| W1 | **Постер / ключевой визуал** | Манифест → фон-градиент → атмосфера (ленты, ореолы, звёзды батчем) → планы пейзажа/форм → крупная типографика → взгляд/критика → проверка → PNG/SVG/PDF. Эталон: `examples/aurora-poster/build.py`. |
| W2 | **Логотип и знак** | Бриф/клише/карта слов → 3 концепции чёрным на белом → тесты и оптические правки → чекпойнт → кит. |
| W3 | **Набор иконок** | Стиль → сетка 24 → 3 шаблона → батч → контактный лист → SVG/PNG-спрайт. |
| W4 | **Соцсети / кампания** | Артборды 1:1, 4:5, 9:16, 16:9, 1200×630 из одного визуала, адаптация а не растяжка, экспорт по артбордам. |
| W5 | **Печать** | CMYK, 300 PPI, bleed `document.setup`, поля, `document.preflight {output:"print"}`, PDF/trim marks. |
| W6 | **Трассировка и стилизация** | `open_file`/`file.place` → `imageTrace.makeAndExpand` → чистка/перекраска → композиция. |
| W7 | **Инфографика и схемы** | Сетка → `create_graph` → аннотации/иконки → акцент → взгляд → экспорт. |
| W8 | **Перекраска/ретема** | `open_file` → `color.used`, `swatch.list` → новые свотчи/`recolor.apply` → сохранить как `-v2`. |
| W9 | **Иллюстрация с фото** | Силуэты и тона → градиенты объёма → одна текстура → `file.place` + `clippingMask` + тонирование. |
| W10 | **Паттерны и генеративные эффекты** | Тайл → `object.pattern.make` → заливка `{pattern:"Имя"}`; мандалы через `transform {rotate, copy:true}`; halftone/duotone/3D. |
| W11 | **Правка существующей работы** | `open_file` → `document.find`/`document.node` → точечные изменения с сохранением id → отчёт об изменениях. |
| W12 | **Живая сессия** | `agent_folders`, `ui_inspect`, `render_preview`/`ui_screenshot`, `invoke_menu`, `answer_dialog`, сохранение в папку агента. |

---

## 7. Шпаргалка по операциям

Точные сниппеты — [references/cookbook.md](references/cookbook.md).

| Что нужно | Как |
|---|---|
| Новый документ | `command_run file.new {width, height, units, colorMode, rasterEffectsPpi, bleed?, name?}`; поля/bleed позже — `document.setup {bleed}` |
| Фигуры | `draw_shape`: `rectangle` (`x,y,width,height,radius`), `ellipse`, `polygon` (`cx,cy,radius,sides`), `star` (`cx,cy,radius1,radius2,points`), `line` (`x1,y1,x2,y2`) + `fill/stroke/opacity/name/effects` |
| Кривые и силуэты | `draw_path {d:"M…C…Z"}` или `points:[{x,y,in?,out?}]`; заливка-градиент, обводка `strokeWidth/dash/cap/join` |
| Градиенты | `fill:{gradient:{kind:"linear"|"radial"|"conic"|"diamond"|"freeform"|"contour", start,end | angle, stops:[{offset,color,opacity?}], method?, spread?, repeats?}}` |
| Текст | `add_text {text,x,y,font,size,color,justify?,width?,height?,fit?,path?,mode?,pathEffect?}` → `command_run text.setStyle {ids, style?, tracking?, leading?, fill?, font?, size?, features?}` |
| Live-эффекты | `apply_effect {ids, effect:"blur.gaussian", params:{radius:24}}`; каталог — `apply_effect {}`; таблица «задача → эффект» — cookbook §16 |
| Пакетные операции | `command_batch {steps:[{id,params}], atomic:true, label}`, ссылки `"$N.path"`/`"$last.path"` |
| Слои/имена/группы | `layer.new {name, top:true}` → `layer.setCurrent {id}`; `name` при создании; `object.group {ids}` → `object.setProps {ids, name}` |
| Свотчи | `swatch.new {name, color}` / `{name, swatch, tint}` → `set_paint {ids, fill:{swatch:"…"}}`; `swatch.edit` обновляет всё связанное |
| Выравнивание | `object.align {ids, horizontal:"left"|"center"|"right", vertical?, to:"selection"|"artboard", artboard?}`; `object.distribute`, `object.distributeSpacing {ids, axis, spacing}` |
| Трансформации | `transform {ids, dx, dy, rotate(CCW°), scale(%), scaleX, scaleY, reflect, shear, origin, copy}` |
| Булевы | `pathfinder {ids, operation:"unite"|"minusFront"|"intersect"|"exclude"|"divide"|"trim"|"merge"|"crop"|"outline"|"minusBack"}`; неразрушающе — `apply_effect pathfinder.add/subtract/…` на группу |
| Маска/паттерн | `object.clippingMask.make {ids:[маска, …]}` (маска сверху); `object.pattern.make {name, tileType, width, height}` → заливка `{pattern:"…"}` |
| График | `create_graph {x,y,width,height,type,csv | series/categories/rows}`; `graph.setType`, `graph.setData`, `graph.design` |
| Трассировка | `imageTrace.makeAndExpand {id, preset}` (`imageTrace.presets {}` — имена пресетов); `imageTrace.expand` |
| Осмотр | `doc_inspect {depth:0|kind|ids|limit}`, `document.find {name|kind|text|within}`, `document.node {id}`, `color.used {limit}`, `document.info` |
| Превью | `render_preview {max_side, artboard}` (PNG-картинка без записи файла); `export {scale}` для файла |
| Сохранение/экспорт | `save_file {path, preview:true}`; `export {path, format?, scale?, artboard?, range?, selection?, outlineText?, options?}` |

---

## 8. Типографика на практике

1. **Узнай шрифты**: `command_run text.fontList {}` → 167 семейств (машино-зависимо); `text.fontList {family:"Montserrat"}` → `styles` + вариативные `axes`. Никогда не выдумывай строку стиля.
2. **Создай текст**: `add_text` с `font`, `size`, `color`, `justify`; для area-текста — `width` и `height` (оба!), `fit:"autoHeight"|"shrinkText"`, `fitMinPercent`.
3. **Настрой стиль**: `text.setStyle {ids, style, tracking (1/1000 em), leading (pt | "auto"), fill, stroke, features:["liga","salt=2"]}`. Для точечной правки диапазонов — `text.setRangeStyle`, `text.editRange`.
4. **Проверь переполнение**: `add_text` вернул `overflow:true` → строки обрезаны и не попадут в экспорт. Увеличь рамку, включи `fit` или уменьши кегль. `document.preflight` тоже покажет `text/overflow` с id.
5. **Текст на пути**: нарисуй путь → `add_text {text, path:id, mode:"onPath", pathEffect?:"rainbow"|"skew"|"3dRibbon"|"stairStep"|"gravity"}`.
6. **Обтекание**: area-текст ниже объекта + `text_wrap {ids:[объект], offset:12}` (снять — `release:true`).
7. **В кривые**: `type.createOutlines {ids}` (необратимо; для экспорта SVG проще `outlineText:true`).
8. **Проверка**: `text.spelling.check {}` → незнакомые слова; `document.fontCoverage {characters}` → покрытие глифов; `text.missingFonts`/`text.replaceFont` при открытии чужих файлов.

Ориентиры для холста 1080 pt по ширине: заголовок 150–220 pt (трекинг −20…−40), дек 32–40 (+100…+140),
eyebrow 22–26 SemiBold/Bold (all caps, +250…+300), мета 24–28 (+120…+200), тело 24–30 (интерлиньяж 1.4).
Для печати тело ≥ 14 pt. Шрифты, которые хорошо работают в паре: Montserrat Black/Futura Md BT/Bodoni Bd BT/
Impact/Clarendon Blk BT (дисплей) + Inter/Calibri/Georgia/Franklin Gothic Medium (текст) + Cascadia Code/
JetBrains Mono (техно/подписи).

---

## 9. Цвет, градиенты, эффекты

- **Цвета**: hex `#rrggbb` (alpha-формы `#rrggbbaa`/`#rgba` отклоняются), `[r,g,b]` 0..1, `{c,m,y,k}`,
  `{gray}`, Lab. `paint.setFill {color}` / `set_paint {ids, fill, stroke, strokeWidth}`.
- **Свотчи — основа ретема**: `swatch.new {name, color}` или `{name, swatch:"Base", tint:40}`; заливка
  `{swatch:"name"}`; `swatch.edit {name, color}` меняет всё связанное разом. `color.used {limit}` — какие
  цвета реально используются.
- **Градиенты**: координаты `start`/`end` — в документных координатах (не в локальных объекта!); `angle` —
  альтернатива для простых заливок; прозрачность стопов 0..1; `kind`: `linear|radial|conic|diamond|freeform|contour`;
  `method`: `classic|perceptual|hue-clockwise|hue-counterclockwise`; `spread`: `pad|repeat|reflect`.
  После больших перемещений объекта градиент перенацеливают `paint.setGradientGeom {start,end}` или
  `paint.editGradient`.
- **Live-эффекты** (134; полный каталог с параметрами и значениями по умолчанию — [references/effects.md](references/effects.md)):
  `blur.gaussian {radius}`, `stylize.dropShadow {x,y,blur,opacity,color}`, `stylize.outerGlow/innerGlow {blur,opacity,color}`,
  `stylize.feather {radius}`, `stylize.roundCorners {radius}` (векторный!), `distort.roughen {size,detail}`,
  `distort.twist`, `distort.zigZag`, `warp.wave/flag/arc/bulge/… {bend}`, `path.offsetPath {offset,joins}`,
  `texture.grain {intensity,contrast,grainType}`, `artistic.*` (watercolor, filmGrain, posterEdges…),
  `sketch.*`, `brushStrokes.*`, `addon.color.halftone {frequency,angle,color}`, `addon.color.duotone`,
  `threeD.extrude/revolve/inflate`, `adjust.hueSaturation/brightnessContrast/curves/levels`, `svg.filter`,
  `pathfinder.add/subtract/intersect/exclude/…` (неразрушающие булевы на группе).
- **Raster-эффекты** (размытия, тени, текстуры, artistic) рендерятся в разрешении `rasterEffectsPpi`: для
  печати ставь 300 при `file.new`; `document.preflight` проверяет разрешение.
- **Прозрачность**: объект `opacity` 0–100 в инструментах; `doc_inspect.opacity` — доля 0–1 → используй
  `opacityPct`. Режимы смешивания — `object.setProps {ids, blend:"Multiply"}`.

---

## 10. Экспорт, форматы, печать

Полная матрица форматов и опций — [references/formats.md](references/formats.md). Коротко:

| Задача | Вызов |
|---|---|
| Нативный файл | `save_file {path:"…​.vectorcraft", preview:true}` (сжатие — `compress:true`) |
| PNG 1× / 2× | `export {path:"…​.png", format:"png", scale:1|2}`; прозрачность — `options` (см. `formats.md → png`) |
| JPEG / WebP | `export {path:"…​.jpg", scale:1, options:{quality:88}}` |
| SVG для логотипа/веба | `export {path:"…​.svg", outlineText:true}` (текст в кривых, без зависимости от шрифтов) |
| PDF (все артборды) | `export {path:"…​.pdf", format:"pdf", range:"1-3"}`; live-текст или `options:{advanced:{outlineText:true}}` |
| AI / EPS / шаблон | `export` с `format:"ai"|"eps"|"template"` (`.ai` — PDF-совместимый) |
| Только выделенное | сначала `select.add {ids}`, затем `export {selection:true, scale:2}` |
| Без пути | `export` без `path` возвращает `dataBase64` (и `bytes`, `format`) |
| Пакет экранов | `document.exportForScreens {folder?, artboards?/range?, …}` — пресеты имён/масштабов |
| Печать | `colorMode:"cmyk"`, `rasterEffectsPpi:300`, `document.setup {bleed:8.5}`, `document.preflight {output:"print", minPpi:300}`, при необходимости `object.createTrimMarks` |

- `export` для PDF/AI по умолчанию пишет **все артборды** (страница на артборд); растровые форматы — только
  артборд 0, если не указан `artboard`/`range`. `artboard` — 0-based, `range` — 1-based (`"1-3, 5"`).
- Ответ экспорта содержит `warnings` — пустой список обязателен к сдаче.
- В живом окне пути сохранения/экспорта — только внутри папок из `agent_folders {}`.

---

## 11. Проверка качества: гейты перед сдачей

| Гейт | Инструмент | Что смотреть |
|---|---|---|
| Взгляд | `render_preview {max_side:900}` + `max_side:200` | Иерархия, баланс, контраст, коллизии, «читается ли в миниатюре»; рубрика из §4 |
| Точность | `doc_inspect {ids:[…]}` | `bounds` текста и объектов, `overflow`, `opacityPct`, `fill`, `history` (подтверждение atomic-батчей) |
| Структура | `doc_inspect {depth:0}`, `document.find`, `document.node` | Слои и имена, лишние/скрытые объекты, нахождение нужного узла |
| Preflight | `document.preflight {output:"screen"|"pdf"|"print", minPpi}` | `checks`: fonts, links, resolution, text; `findings` с id — исправить и повторить |
| Текст | `text.spelling.check {}`, `document.fontCoverage`, `text.missingFonts` | Опечатки, отсутствующие глифы/шрифты |
| Экспорт | `export` → `warnings` | Пусто; иначе исправить (например, переполнение текста) |

Помни: `render_preview` и `screenshot` возвращают картинку как image-контент — если ты её не посмотрел,
этап не считается проверенным. При итерациях смотри на изменённую область (`export {selection:true}` или
`render_preview {artboard}`).

---

## 12. Живое окно, headless и безопасность

- **Живое окно**: человек включает *Edit › Preferences › AI Integrations → Let AI agents use this window* и
  *Allow Agent Control*. Приложение публикует `agent-connection.json` в `%APPDATA%\VectorCraft\`; обычный
  `vectorcraft-cli mcp` находит окно сам (без портов и токенов в конфиге). Файлы агента — в agent folders
  (`agent_folders {}`, по умолчанию `Documents\ArtCraft\Agents\VectorCraft`).
- **UI-инструменты** (только живое окно): `ui_inspect`, `ui_screenshot`, `invoke_menu` (включая UI-команды
  `ui:true`: `view.fitArtboard`, `view.zoomIn`, `window.*`), `open_panel`, `select_tool`, `pointer_gesture`,
  `press_key`, `type_text`, `answer_dialog`. В headless они возвращают ошибку «нужно окно».
- **Headless**: приватная сессия, полный движок, без окна и UI-инструментов. Для изоляции файлов —
  `--automation-read-root` / `--automation-write-root` (через `VECTORCRAFT_MCP_ARGS`).
- **Настройки AI-интеграций агенту недоступны для изменения** — никогда не пытайся включить их из MCP;
  попроси пользователя или укажи пункт меню. Не используй устаревший `--connect`.
- **Этикет**: в живом окне пользователь смотрит — объединяй правки в atomic-батчи с понятными `label`,
  сохраняй контрольные точки перед рискованными изменениями, сообщай, куда сохранены файлы.
- **Запуск приложения**: `powershell -ExecutionPolicy Bypass -File scripts\start-vectorcraft-app.ps1 [-File макет] [-WaitAgent 30]`.

---

## 13. Скрипты, примеры, воспроизводимость

- `scripts/vc.py` — лёгкий Python-клиент к тому же MCP (headless по умолчанию): `VectorCraft()` c
  `call/run/batch/shape/path/text/effect/inspect/preview/save/export`. CLI: `python scripts\vc.py tools|run|call|preview`.
- `examples/aurora-poster/build.py` — проверенный эталон (1080×1350: градиентное небо, 52 звезды одним
  батчем, три размытые ленты-сияния, ореол и луна, три плана гор, типографика Montserrat, экспорт
  `.vectorcraft` + PNG + SVG). Запуск: `python examples\aurora-poster\build.py` (результаты в `out/`).
- `scripts/refresh-reference.py` — перегенерировать `references/` из установленного движка (после
  обновления VectorCraft): команды, MCP-инструменты, эффекты, форматы, шрифты, manifest.
- `scripts/validate-docs.py [--live]` — гейт качества документации: обязательные файлы, согласованность
  manifest и сгенерированных страниц, существование всех упомянутых id команд/инструментов/эффектов,
  ссылки, front matter; с `--live` — сверка с живым движком.
- `scripts/mcp-connect.py` — MCP-лаунчер для `opencode.jsonc`; `scripts/start-vectorcraft-app.ps1` — запуск
  приложения. Детали и устранение неполадок — [references/scripting.md](references/scripting.md).
- Прямой CLI-батч без MCP: `vectorcraft-cli run --commands steps.json --export out.png --export out.svg`
  (только id команд движка: `shape.rectangle`, `text.create`, `paint.setFill`, …).

---

## 14. Ловушки (топ-12; полный список — [references/traps.md](references/traps.md))

1. **Забытый `stroke`/`fill`** → белая заливка и чёрная обводка 1 pt. Передавай оба всегда.
2. **MCP-инструмент как id команды**: `command_run {id:"apply_effect"}` → ошибка. В движке это `effect.apply`,
   `shape.*`, `text.create`; `apply_effect` — отдельный инструмент. В CLI `run` шаги `draw_shape` тоже не работают.
3. **Шкала прозрачности**: инструменты 0–100, стопы градиента 0–1, `doc_inspect.opacity` 0–1 → используй `opacityPct`.
4. **Градиент в документных координатах**: после `transform` большого объекта градиент остаётся на месте — перенацель `paint.setGradientGeom`.
5. **`add_text` без стиля** = Regular; вес/трекинг — через `text.setStyle`; несуществующий стиль — ошибка; сначала `text.fontList {family}`.
6. **Переполнение текста**: `overflow:true` = обрезанные строки не рисуются. Лечи `fit`, рамкой, кеглем; проверяй `document.preflight`.
7. **UI-инструменты в headless** возвращают ошибку — это нормально; включи живое окно или используй движковые аналоги.
8. **Живое окно ограничивает файлы папками агента** (`agent_folders {}`); в headless с automation roots — только ими.
9. **Сессия в памяти**: без `save_file` документ исчезнет при перезапуске MCP-сервера.
10. **Команды без `ids` действуют на выделение** — передавай `ids` или управляй `select.add`/`select.none`.
11. **Растровые эффекты** рендерятся в `rasterEffectsPpi` — для печати 300; иначе preflight найдёт низкое разрешение.
12. **PowerShell `>` пишет UTF-16**, а консоль cp1251 искажает кириллицу — ставь `$env:PYTHONUTF8='1'` и перехватывай вывод через Python.

---

## 15. Конкуренты и почему этот скилл — лучший

Разбор 40+ репозиториев GitHub (skill-ы Anthropic canvas-design, logo-design-skill, huashu-design, oil-ui,
ui-ux-pro-max, design-extract; MCP-серверы mcp-for-blender, Figma-Context-MCP, penpot-mcp, drawio-mcp,
op-studio, svgdiagram, iso-topology, excalidraw-mcp, photoshop-mcp, illustrator-mcp-server и др.) — в
[references/competitors.md](references/competitors.md). Что взято и почему скилл сильнее:

| Идея | Источник | В этом скилле |
|---|---|---|
| Манифест арт-направления, «уточняй, а не добавляй» | canvas-design | Фаза 0 и Фаза 5 протокола; `design-craft.md` §1, §10 |
| Исследование 6 → 3 → 1, north star, 3 направления рядом | huashu-design, oil-ui | Открытый бриф (§4), W2, `workflows.md` |
| Логотип: чёрно-белый first, 16 px/инверсия/прищур/зеркало/полка, чекпойнт STOP | logo-design-skill | W2, `design-craft.md` §9 |
| Библиотека стилей с рецептами, `DESIGN.md`-токены | huashu-design, ui-ux-pro-max, oil-ui, design-extract | §6 стилей; §11 токенов |
| Живое управление приложением + `look`-верификация | mcp-for-blender, excalidraw-mcp, figwright | Живое окно, `render_preview`/`ui_screenshot` в каждом цикле |
| Компактные выборки состояния (экономия контекста) | mcp-for-blender, Figma-Context-MCP | `doc_inspect` с `depth/kind/ids/limit`, `document.find/node` |
| 34 инструмента + поиск по 1 719 командам вместо стены из 100+ инструментов | урок photoshop-mcp / adobe-mcp | `command_list {filter, query, menu, brief}`, генерируемые справочники |
| Детерминированные рецепты и шаблоны | svgdiagram, drawio-mcp | `cookbook.md` (всё проверено), `vc.py`, батчи, пример |
| Вторая правка сохраняет id, объясняет изменения | iso-topology | W11, §4 |
| Гейты «Дизайнер → Ревьюер → Корректор» | scientific-illustrator | Рубрика + preflight/spelling/overflow |
| Редактируемый результат, а не «запечённый» растр | genai-mesh-gradient | Live-эффекты, `outlineText` только на экспорте |

**Итог:** полноценный профессиональный движок (1 719 команд, 24 формата экспорта, CMYK/preflight, 134
live-эффекта, 167 шрифтов) + 34 MCP-инструмента с алиасами и живым окном + ремесло, написанное под глаголы
VectorCraft + обязательный цикл визуальной проверки + проверенные на 0.26 рецепты + воспроизводимость
(`vc.py`, регенерация справочников, валидатор).

---

## 16. Карта справочников

| Файл | Содержание |
|---|---|
| [references/design-craft.md](references/design-craft.md) | Манифест, композиция, цвет и палитры, типографика, стили, логотипы/иконки, рубрика критики, токены |
| [references/workflows.md](references/workflows.md) | 12 сквозных плейбуков W1–W12 с фазами Look/Critique/Check/Deliver |
| [references/cookbook.md](references/cookbook.md) | Проверенные сниппеты: размеры холстов, градиенты, эффекты, батчи, слои, свотчи, булевы, графики, экспорт, скрипты, UI |
| [references/traps.md](references/traps.md) | Все грабли 0.26 с объяснением и обходом |
| [references/live-app.md](references/live-app.md) | Живое окно, AI Integrations, agent folders, UI-инструменты, безопасность |
| [references/scripting.md](references/scripting.md) | `vc.py`, CLI `run/convert/info`, JSON-RPC, поддержка скилла, устранение неполадок |
| [references/competitors.md](references/competitors.md) | Обзор конкурентов на GitHub, их плюсы/минусы и таблица заимствований |
| [references/mcp-tools.md](references/mcp-tools.md) | **Генерируется:** 34 MCP-инструмента со схемами аргументов, prompts и resources |
| [references/commands-index.md](references/commands-index.md) + `commands/<ns>.md` | **Генерируется:** все 1 719 команд по 84 пространствам имён |
| [references/effects.md](references/effects.md) | **Генерируется:** каталог 134 live-эффектов с параметрами и значениями по умолчанию |
| [references/formats.md](references/formats.md) | **Генерируется:** 36 читаемых / 24 записываемых формата и все опции экспорта |
| [references/fonts.md](references/fonts.md) | **Генерируется:** 167 установленных семейств шрифтов |
| [references/manifest.json](references/manifest.json) | Версия движка, дата генерации, счётчики, списки файлов и пространств имён |
| [examples/aurora-poster/build.py](examples/aurora-poster/build.py) | Эталонный пример (запускается без LLM) |

---

## 17. Финальный чек-лист перед сдачей

- [ ] Манифест/идея есть; выбранный стиль выдержан во всех элементах.
- [ ] Финальные артборды отрендерены и просмотрены (полный размер + миниатюра 200 px).
- [ ] Иерархия, поля, выравнивание, отступы проверены; текст нигде не сталкивается и не обрезан.
- [ ] Шрифты: установленное семейство + существующий стиль, роли выдержаны, трекинг/интерлиньяж, опечатки проверены.
- [ ] Цвет: ≤ 3 основных + акцент, контраст текста достаточен, градиенты чистые.
- [ ] Ремесло: единые радиусы/обводки/отступы, осмысленные имена слоёв и объектов.
- [ ] `document.preflight` без провалов; `export` без `warnings`.
- [ ] Сохранён `.vectorcraft` + экспортный набор (PNG 1×/2×, SVG с кривыми для логотипов, PDF для печати).
- [ ] Пользователю сообщено: что сделано, где файлы, какие шрифты/цвета, что можно улучшить дальше.
