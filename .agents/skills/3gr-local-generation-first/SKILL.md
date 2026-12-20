---
name: 3gr-local-generation-first
description: >-
  Правило проекта 3GR_Master: арт делается СВОЕЙ локальной связкой в первую очередь
  - z-image-turbo (sd-server :8687, ~20 с за кадр) для картинок, ComfyUI с
  Qwen-Image 2.1 для читаемых надписей, точной перекраски, вырезания фона, правки
  по референсу и 3D, Real-ESRGAN для апскейла, Blender для правки меша. Скачивание
  готового - только второй эшелон для фонового и неключевого; облачные генераторы
  (ImageGen, VideoGen, любые hosted API) - не маршрут. Использовать ВСЕГДА, когда
  речь о любом ассете игры, а не только по прямому запросу «сгенерируй»: «собери
  сцену/уровень», «нужен ассет», «сделай арт/фон/заставку/спрайт», «продолжи
  уровень», «сделай glb», «text to image», «text to 3D», «убери фон», «увеличь
  картинку», «доработай игру» внутри F:\Pets\Projects\local_tools\3GR_Master.
  Содержит лестницу приоритетов, маршрутизацию движков и порты, MCP-инструменты
  assets, схему JSON-плана пака, инвариант арбитража GPU, замеры z-image, границы
  img2img, рычаги 3D и multiview, Blender-шаги и типовые грабли.
agent_created: true
---

# Локальная генерация — в первую очередь

Правило проекта. Внутри `F:\Pets\Projects\local_tools\3GR_Master` (в первую
очередь `projects/<engine>/<name>/`, для three.js — `projects/three/<name>/`) свой
арт делается **своей** связкой. Скачать готовое — не грех, но это **второй** эшелон.

**Канонический источник правила — сам проект:**
`F:\Pets\Projects\local_tools\3GR_Master\ASSET-POLICY.md`,
`AGENTS.md` и раздел «Asset generation» в `pi-home-three/SYSTEM.md`. Этот скилл —
операционная выжимка; при расхождении верить проекту.

## 0. Лестница приоритетов

| # | Шаг | Что сюда попадает |
|---|---|---|
| 1 | **Локальная генерация** | персонажи, враги, боссы, оружие, предметы, ключевой арт, заставки, айдентика, сцены уровня |
| 2 | **Локальная генерация + постобработка** | апскейл, смена настроения, варианты, кроп под пропорции |
| 3 | **Интернет-ассет** | бесшовные тайлы, паттерны, звук, шрифты, референс, временная заглушка |
| 4 | Спросить пользователя | неясно, к какому эшелону отнести |

**Почему локальная генерация первая.** Персонаж, враг или ключевая сцена, которые
уже стоят в чужой игре, обесценивают проект сильнее, чем сэкономленные полчаса.
Плюс: единый стиль, воспроизводимость по `seed`, отсутствие лицензионных
вопросов, согласованность пайплайна.

**Что нельзя:** `ImageGen`, `VideoGen`, любой hosted text-to-image / text-to-video.
Это не про запрет скачивания, а про то, что генерация должна быть своей.

**Скачивание — как не навредить:** лицензия прежде файла (запись в
`NOTICE`/`CREDITS`: источник, автор, лицензия, дата); CC0/CC-BY/MIT безопасно,
CC-BY-NC/ND — не тащить в игру, которая может продаваться; не тащить то, что
станет лицом игры (видно в меню/трейлере → это уже эшелон 1); приводить к
палитре проекта; сообщать пользователю, что скачано.

## 1. Маршрутизация движков

| Движок | Когда | Цена |
|---|---|---|
| **z-image-turbo** `bin/sd-vulkan/sd-server.exe` :8687 | **по умолчанию**: фоны, спрайты, сцены, пропы | ~20 с @768², ~45 с @1856×768, **3.8 ГБ VRAM** |
| ComfyUI `t2i` (Qwen-Image 2.1) :8188 | арт с **читаемой надписью** (заставка, титул, лого) | ~12 мин, 8.9 ГБ |
| ComfyUI `edit` (Qwen-Image-Edit) | правка по 1–2 референсам, перенос персонажа/стиля с сохранением композиции, надписи | ~12 мин |
| ComfyUI `color_swap` | **точная** перекраска с сохранением формы | ~12 мин |
| ComfyUI `remove_bg_fast` (BiRefNet) | вырезание фона | 24 с |
| ComfyUI `remove_bg` (Qwen-Image edit) | запасной путь, если BiRefNet испортил конкретный кадр | ~12 мин |
| Real-ESRGAN (`bin/Real-ESRGAN-ncnn-vulkan`) | увеличение готовой картинки | 1856×768 → 2× за 14 с; VRAM-арбитраж **не занимает** |
| ComfyUI `to_3d_high` (Pixal3D/TRELLIS.2) | **3D по умолчанию**: UV + PBR, реагирует на свет | ~17–18 мин |
| ComfyUI `to_3d_high_multiview` (Pixal3D) | 4 ракурса → один меш, тот же бюджет времени | ~17–18 мин |
| ComfyUI `to_3d_economy` (TripoSplat) | 3D-превью; **без UV**, unlit | ~3 мин |
| **Blender** `blender --background --python` | **DCC-шаг поверх GLB**: риг + анимация, ретопология/UV, GLB↔FBX, перебейк текстур, превью | headless; VRAM-арбитраж **не занимает** |
| Qwen2.5-VL-7B `bin/llama-mtmd` :8082 | «посмотри, что получилось» | ~5.5 ГБ VRAM (резидентная, не рядом с движком) |

Задача сама выбирает движок: `engine: "auto"` → `image` и `recolor` в z-image,
`upscale` — в Real-ESRGAN (`none`, бэкенд не переключает), всё остальное
(`mask`, `3d`, `edit`) — в ComfyUI. Принудительно: `"engine": "comfy"` (надписи,
Qwen-Image) или `"engine": "z-image"` (только `image`/`recolor`; для других kind
планировщик вернёт ошибку). Синонимы: `comfy` = `comfyui`/`qwen`/`qwen-image`,
`z-image` = `zimage`/`z_image`/`sd`/`fast`.

**3D: качество в приоритете.** `quality: "high"` — дефолт пака и `AssetPipeline`
(~16–18 мин). Скорость регулируется не понижением качества, а двумя полями:

- **`faces_3d`** — сколько граней оставить после `186 DecimateMesh`. В воркфлоу
  стоит `target_face_count: 700000` → **~40 МБ на проп**. Для 2D-игры, где спрайт
  занимает ~15 % высоты кадра, ставить **5 000–20 000**. Это не оптимизация, а
  обязательный шаг: 40 МБ на проп web-игра не переживёт.
- **`steps_3d`** — суммарно 56 шагов на 4 сэмплера (узлы 3/12/18/23 = 12/12/20/12).
  Время почти линейно: shape ~35–38 с/ит, texture ~18 с/ит.

**`resolution_3d` — НЕ рычаг** (проверено замером): 512 дал 1051.6 с / 698 448
граней / 40.2 МБ, 1024 — 955.7 с / 698 818 граней / 42.1 МБ. Разницы нет, 1024
вышел даже быстрее (первый прогон платил за холодную загрузку весов). Поле едет в
`312 ImageCropToMask`, то есть меняет размер входной картинки, а TRELLIS.2 всё
равно приводит её к своему внутреннему размеру.

**Multiview — когда важна спина и силуэт.** `to_3d_high` видит одну картинку и
достраивает невидимое, отсюда мягкий силуэт и «расплавленная» спина. Multiview
(`to_3d_high_multiview`, `asset_to_3d_multiview`) ставит ту же сеть на 4 вида
фиксированной орбиты. Контракт:

- порядок видов — `front, left, back, right`; первый становится «передом» меша,
  подмножество допустимо, но нода предупреждает, если первый вид не `front`;
- каждый вид — **квадрат**, объект на альфе или на чёрном, ~1/1.1 кадра, и
  **одинаковый масштаб во всех видах**. Резать панели по собственному bbox
  нельзя — масштабы разойдутся и меш выйдет перекошенным;
- лист режется `tools/split_sheet.py` (общий масштаб по построению; `--layout
  2x2`, `--order`, `--align union`), плоский фон листа — `tools/sheet_key.py`
  (BiRefNet на 4 фигурах может склеить панели в одну маску);
- `resolution`/`resolution_3d` у multiview нет: нода сама нормализует виды в 1024.

**GLB из `to_3d_*` — статичный.** Проверено по 11 файлам: `skins 0, animations 0`.
`AnimationMixer`/`AnimationPlayer` на таком меше не играет ничего — это природа
пайплайна, а не поломка экспорта. Анимация — отдельный шаг: риг в Blender
(`tools/blender_mesh_prep.py` — decimate/transforms/пол → `tools/blender_rig_prep.py`
— voxel remesh + перезапекание → `tools/glb_to_rig_ready_fbx.py` — сварка и
конвертация в FBX → AccuRIG/риггер → обратно GLB) или Mesh2Motion, если он
установлен. Проверка результата — `tools/glb_inspect.py <file.glb>`
(печатает `skins`/`animations` и вердикт «static mesh / rigged but clip-less /
rigged and animated»).

**Blender — то, что ComfyUI не делает.** `to_3d_*` отдаёт **сырой** GLB и на этом
останавливается. Всё, что требует *редактирования* меша, идёт через Blender в фоне
(`blender --background --python <script.py>`): авто-риг + ретаргет анимации,
quad-ретопология и чистка UV, конвертация GLB↔FBX↔OBJ, перебейк текстур,
headless-превью. Путь — `BLENDER_EXE` (`cmd\_env.cmd`,
`E:\Programs\Blender\blender.exe`, 5.2.2 LTS); наличие проверяет `cmd\doctor.cmd`
(строка `blender`). В арбитраже VRAM **не участвует** — как Real-ESRGAN, headless
держится в сотнях МБ и стоит рядом с ComfyUI (но тяжёлый GPU-рендер EEVEE/Cycles
всё же конкурирует за карту — запускать между генерациями). Не найден — просто не
предлагать риг/анимацию; картинки и 3D-меш это не ломает.

Готовые скрипты в `tools/`:

| Скрипт | Что делает |
|---|---|
| `blender_preview.py` | 3 ракурса (front/3-4/side) через Cycles CPU + разбор bbox и позы (T/A/узкий) |
| `blender_closeup.py` | крупный план произвольной точки (`frame_width = 2·radius·(18/lens)`) |
| `blender_turntable.py` | 4 станции поворота с вращающимся светом — «спина выглядит так» |
| `blender_clay.py` | clay-рендер без текстур — отделить геометрию от проекции текстур |
| `blender_mesh_prep.py` | decimate, apply transforms, поставить на пол/центр перед ригом |
| `blender_rig_prep.py` | voxel remesh + перезапекание текстур: лечит «суп из патчей» под bone heat |
| `glb_to_rig_ready_fbx.py` | GLB → FBX со сваркой `remove_doubles` (0.5 мм) для AccuRIG |
| `glb_inspect.py` | что реально внутри GLB: шеллы, граничные рёбра, UV, скины, клипы |
| `glb_orient.py` / `glb_up_axis.py` / `glb_level.py` | разворот на 180°, вертикаль, выравнивание по камере |
| `glb_uv_overlap.py`, `glb_isolate_subject.py`, `glb_strip_base.py`, `glb_extract_textures.py` | диагностика и чистка UV/субъекта/подложки/текстур |
| `split_sheet.py`, `sheet_key.py` | нарезка character-sheet на 4 вида и ключ плоского фона |

## 2. Маршрут запуска

### CLI (из bash агента — Git Bash)

```bash
cd F:/Pets/Projects/local_tools/3GR_Master
./.venv/Scripts/python.exe tools/generate.py --project projects/three/<name> --jobs <plan.json>
./.venv/Scripts/python.exe tools/generate.py --project projects/three/<name> --jobs <plan.json> --detach
./.venv/Scripts/python.exe tools/generate.py --status     # кто держит карту
```

- `--project` можно не указывать: без него берётся `data/active_project.txt`
  (активный проект, который пишет лаунчер). Голое имя резолвится в
  `projects/three/<name>` (`threejs.config.resolve_project`).
- **`--detach` обязателен для любого пака с 3D или длинной задачей**: процесс,
  запущенный из шелла, умирает вместе с ним (уже теряли `spore-shroom` на 7/12
  сэмплера). `--detach` перезапускает пак в отдельной группе процессов, печатает
  pid и путь лога `logs/generate-<plan-stem>.log`; дальше следить через
  `--status`, `data/gen-status.json`, `logs/generate.log`.
- Прочие флаги: `--json` (сырой отчёт), `--no-stop-llm` (не останавливать LLM —
  теряется весь выигрыш), `--keep-comfy` (оставить бэкенд резидентным — будет
  драться с LLM).
- `cmd\gen.cmd` и `gs gen` — тонкие обёртки над тем же скриптом для `cmd.exe`
  пользователя. **Из Git Bash `.cmd` не запускаются** (`command not found`,
  exit 127) — звать python напрямую.
- План — либо голый массив задач, либо `{"project": "...", "jobs": [...]}`;
  пример со всеми полями — `assets/pack.example.json`.

**Один запуск на весь список.** Каждый отдельный вызов — новый старт движка и
перезагрузка весов. Пак из восьми задач = один старт. Пока пак идёт, LLM
останавливается и поднимается обратно в `finally`; тишина в несколько минут —
штатно, не ретраить (второй запуск встанет на `data/gen.lock`).

### MCP `assets` — то же самое из агента (pi и WorkBuddy)

Сервер один — `threejs.mcp.assets_mcp_server`, описан в `mcp/registry.json`
(`engines: threejs, godot, roblox`, `workbuddy.enabled: true`, timeout 7200 с).
`gs mcp-sync --apply` разворачивает реестр в `pi-home-*/mcp.json` и
`~/.workbuddy-ai/mcp.json`; руками эти файлы не правятся. Если инструмента не
видно в сессии WorkBuddy — проверить, что сервер не `disabled`, и перезагрузить
клиент.

| Инструмент | Что делает |
|---|---|
| `asset_generate_pack(project, jobs / jobs_json, stop_llm, keep_comfy)` | **предпочтительно**: весь пак за один вызов, возвращает `files` с `rel`/`url`, тайминги и VRAM-таймлайн |
| `asset_image(prompt, name, resolution, aspect_ratio, steps, seed)` | одиночная картинка — идёт через **ComfyUI Qwen-Image** (~12 мин), не z-image; для быстрых картинок — пак с `kind: "image"` |
| `asset_edit(images, instruction, name)` | 1–2 референса + инструкция (Qwen-Image-Edit) |
| `asset_remove_bg(image / images=[...], name, fast)` | вырезание фона; пачкой — `images=[...]`, результат рядом с исходником `<dir>/<stem>-nobg.png` |
| `asset_to_3d(image, name, quality, ...)` | картинка → GLB; **дефолт `quality="economy"`** — для lit-сцены явно `"high"` |
| `asset_to_3d_multiview(views, name, steps, faces, seed)` | 4 вида → GLB (порядок `front,left,back,right`, равный масштаб) |
| `asset_character(prompt, name, quality, ...)` | text → image → cut-out → GLB; дефолт `quality="economy"` |
| `assets_scheduler()` | кто держит карту (LLM / z-image / ComfyUI), VRAM, лок |
| `assets_status()` | состояние пайплайна, воркфлоу, что уже лежит в `assets/` |
| `comfy_control(action)` | `start` / `stop` / `status` сайдкара ComfyUI |
| `asset_list(kind)` | что произведено в `assets/` |

Одиночные инструменты пишут в репозиторный `assets/<images|masks|3d|...>/`, а
`asset_generate_pack` кладёт файлы в проект по `out` (или в
`public/assets/...`). Правило «один вызов на пак» и запрет облачных генераторов
действуют и здесь: форма вызова меняется, политика — нет.

## 3. Схема JSON-плана

```json
{
  "project": "projects/three/my_game",
  "jobs": [
    { "kind": "image", "name": "far-back-2", "prompt": "…",
      "aspect_ratio": "21:9 (Ultrawide)", "megapixels": 1.5, "steps": 8, "seed": 11,
      "out": "public/assets/level_1/raw/far_back_2.png" },

    { "kind": "image", "name": "splash", "engine": "comfy",
      "prompt": "title art with the words DedSpace 2D", "out": "public/assets/menu_splash.png" },

    { "kind": "mask", "name": "mid-layer-2-cut", "from": "mid-layer-2",
      "out": "public/assets/level_1/mid_layer.png" },

    { "kind": "upscale", "name": "far-back-2-x2", "from": "far-back-2", "scale": 2,
      "out": "public/assets/level_1/raw/far_back_2@2x.png" },

    { "kind": "recolor", "name": "far-back-2-dusk", "from": "far-back-2",
      "strength": 0.5, "prompt": "the same scene at dusk, amber palette",
      "out": "public/assets/level_1/raw/far_back_2_dusk.png" },

    { "kind": "edit", "name": "title-with-hero",
      "images": ["public/assets/menu_splash.png", "far-back-2"],
      "prompt": "replace the figure in <image1> with the character from <image2>, keep text and layout",
      "out": "public/assets/menu_splash_hero.png" },

    { "kind": "3d", "name": "spore-shroom", "from": "spore-shroom-concept",
      "quality": "high", "faces_3d": 12000,
      "out": "public/assets/3d/spore_shroom.glb" }
  ]
}
```

Поля (полностью — `threejs/assets/scheduler.py`, `Job.from_dict`, и
`assets/pack.example.json`):

| поле | смысл |
|---|---|
| `kind` | `image` \| `mask` \| `3d` \| `upscale` \| `recolor` \| `edit` (алиасы: `t2i`, `nobg`, `mesh`, `character`, `esrgan`, `img2img`, `ref`…) |
| `engine` | `auto` \| `z-image` \| `comfy` |
| `from` / `image` / `source` | имя более ранней задачи пака (цепочка в одной сессии) **или** путь к файлу относительно проекта |
| `images` | только для `edit`: список референсов в порядке графа — первый становится `<image1>` и задаёт пропорции результата |
| `out` | путь относительно проекта. **Без него пак кладёт в `public/assets/<images\|masks\|3d>/<name>.<ext>`**; неосновные артефакты (splat, превью) получают суффикс `-<kind>` |
| `megapixels` | реальный размер; на z-image-пути выводится из `aspect_ratio` + `megapixels` |
| `width`/`height` | явный размер для z-image (кратно 64), перебивает `aspect_ratio` |
| `resolution` | **только** подсказка text-encoder'у ComfyUI; на z-image не используется |
| `faces_3d` | сколько граней оставить у 3D-меша — **главный рычаг выхода** (дефолт графа 700 000 ≈ 40 МБ; ставить 5 000–20 000) |
| `steps_3d` | суммарные шаги 4 сэмплеров (56 по умолчанию) — линейный рычаг времени |
| `resolution_3d` | размер входной картинки для 3D. **Замером признан no-op** — не использовать как рычаг |
| `quality` | `high` (по умолчанию) \| `economy` |
| `scale` / `upscale_model` | для `upscale` (`realesrgan-x4plus`, `realesrgan-x4plus-anime`, `realesr-animevideov3-x2/x3/x4`) |
| `strength` | для `recolor` (0.1–0.95, дефолт 0.65) |
| `steps`, `seed`, `cfg`, `guidance`, `negative`, `fast`, `remove_bg_first` | переопределения |

**Порядок задач.** Движок переключается при смене: одна карта держит либо
sd-server, либо ComfyUI. Поэтому группировать — сначала все картинки, потом все
маски/3D/edit, а не чередовать. `upscale` бэкенд не переключает.

**`kind: "3d"` без `from`/`image`, но с `prompt`** — полный цикл text → image →
cut-out → mesh одной задачей; промежуточные картинка и маска тоже возвращаются в
`files`.

## 4. Инвариант VRAM

```
не более одного из:  llama-server :8080   XOR   sd-server :8687   XOR   ComfyUI :8188
```

Real-ESRGAN и Blender — исключения (сотни МБ), они не считаются. Qwen2.5-VL
(:8082, `cmd\vlm.cmd`) — резидентная модель, с движком не сосуществует.

- `--status` / `assets_scheduler` показывают владельца карты и `data/gen.lock`.
- Пока идёт пак, `llm :8080 : down` — норма, а не падение.
- `data/gen-status.json` — живой снапшот таймлайна.
- Не поднимать движок руками и не оставлять рядом с LLM. `comfy_control("start")`
  — только для прогрева или отладки, пока агент простаивает.

## 5. Границы z-image img2img (`kind: "recolor"`) и `edit`

Проверено вживую:

- **Inpaint нет.** `mask`/`mask_image` на `/sdapi/v1/img2img` принимаются и
  игнорируются для Z-Image.
- **`strength` торгует композицию на послушание.** На спрайте 768²: `0.25`
  сохранил силуэт почти точно, но палитру почти не сменил; `0.55` сменил палитру
  и пересочинил кадр. Настройки, которая делает и то и другое, нет.
- Размер источника **наследуется** (из PNG IHDR), поэтому пропорции не теряются.

Вывод: «тот же спрайт, другой цвет» → `color_swap` в ComfyUI. «Сохранить
композицию и заменить/добавить деталь или надпись» → `kind: "edit"` (Qwen-Image-
Edit, 1–2 референса; латент собирается из референсов, поэтому `aspect_ratio`/
`megapixels` тут не работают — форму задаёт первый референс). `recolor` — для
вариаций и смены настроения, где дрейф и есть цель.

## 6. Мониторинг

```bash
./.venv/Scripts/python.exe tools/generate.py --status
tail -40 logs/generate.log                                    # job_begin / job_end / engine=
tail -40 logs/generate-<plan>.log                             # вывод detached-прогона
tail -c 1200 logs/comfy-sidecar.log | tr '\r' '\n' | tail -12  # прогресс ComfyUI
tail -c 600 logs/sd-sidecar.log | tr '\r' '\n' | tail -6       # загрузка z-image
cat data/gen-status.json
```

`comfy-sidecar.log` пишет через `\r` — читать только после `tr '\r' '\n'`. И
помнить: он **дописывается**, поэтому хвост может показывать прогресс прошлого
прогона; сверять со временем старта в `generate.log`.

Если пак остановлен/упал, а файлы остались в `data/gen-staging/<run>/` — их можно
достать без перегенерации: `tools/place_staged.py --project <path> --jobs <plan>
--run data/gen-staging/<run> [--dry-run]`.

## 7. Постобработка

Сгенерированное — сырьё, а не готовый слой:

1. Кроп под пропорции уровня + **равномерный** скейл (без растяжения).
   Образец: `tools/level1_fit.py` (21:9 → 3:1, 2170×725).
2. Разложить по путям, которые ждёт сцена, а не по дефолтному `assets/images/`.
3. Проверить, что сцена их видит: 404 на новый путь — частая причина
   «нарисовали, а на экране старое». Гейты: `tools/pagecheck.py` (резолвит
   importmap и ассеты) и `tools/tscheck.py`; уровень — `tools/level_lint.py`.

## 8. Грабли

- **`--detach` для 3D.** Процесс из шелла умирает вместе с ним — без `--detach`
  длинный пак обрывается на середине сэмплера без `job_end`.
- **Одиночные MCP-инструменты ≠ быстрый путь.** `asset_image` идёт через ComfyUI
  (~12 мин); z-image включается в паке (`kind: "image"`, `engine: "auto"`).
  `asset_to_3d`/`asset_character` по умолчанию `economy` — явно передавать
  `"high"`.
- **Multiview без равного масштаба** даёт перекошенный меш молча: резать лист
  только `tools/split_sheet.py` (или орто-рендер), не по bbox панелей.
- **404 на новые пути** — сцена отрабатывает раньше, чем файлы появились. Сектор
  обязан быть необязательным.
- **Прогресс в логе отстаёт** — tqdm буферизуется; верить mtime файла лога.
- **Долгая тишина в пакете** — штатно. Не ретраить: повторный запуск встанет на локе.
- **Свежесть сборки по размеру pck не проверить** — правка float-значений не
  меняет размер; смотреть mtime и содержимое.
- **`tools/` не попадает в web-экспорт** при `export_filter="resources"` — новый
  скрипт вписывать в `export_files`, проверять по логу `grep "Storing File:"`.
- **Первая генерация после старта sd-server дорогая** (~60–75 с): ленивое
  построение графа. Вторая и дальше — ~20 с. Не считать это регрессом.
- **Старт ComfyUI — ~47 с, а не ~7 мин.** Все ноды наших воркфлоу оказались
  родными (`comfy_extras/`), поэтому клиент стартует с
  `--disable-all-custom-nodes --whitelist-custom-nodes ComfyUI-GGUF` и не платит
  ~250 с за импорт 25 сторонних паков (`ComfyUI-Trellis2` — 118 с,
  `ComfyUI-Easy-Use` — 60 с). Список — `config.COMFY_CUSTOM_NODES`,
  `THREE_COMFY_CUSTOM_NODES=*` возвращает «грузить всё». Новый воркфлоу с
  незнакомым паком падает **громкой 400 с именем класса**, а не тихой порчей
  картинки — если увидел такое, допиши папку в список.
- **После перезагрузки первый z-image дороже на ~15–50 с** — mmap-фолт 4.5 ГБ
  gguf идёт на скорости диска (~100 МБ/с). Прогресс-бар с `MB/s` в
  `sd-sidecar.log` — это фолт весов, а не сэмплинг.
- **`.cmd` из Git Bash не запускаются** (`command not found`, exit 127); из bash
  звать `./.venv/Scripts/python.exe ...`. `2>nul` в bash создаёт файл `nul` —
  отбрасывать через `2>/dev/null`.
- **`taskkill /PID` из Git Bash** ломается о конвертацию путей — нужен
  `MSYS_NO_PATHCONV=1`.
- **Процесс, запущенный из шелла, умирает вместе с ним** — sd-server поднимать
  detached (это уже делает `SdServer.start()`).
- **Вырезание фона:** несколько картинок — одним вызовом `asset_remove_bg(images=[...])`;
  результат пишется рядом с исходником (`<dir>/<stem>-nobg.png`), `-nobg` в `name`
  не дописывать. **Затыкать дыру копированием одного ассета под чужим именем
  нельзя** — сцена с подменённой картинкой рисуется без единой ошибки.
- **GLB статичен** — `skins`/`animations` нулевые; проверять `tools/glb_inspect.py`
  до того, как обещать анимацию.
- **Отчёт** — перечислять `files` из отчёта, а не список задач. Если задача упала,
  сказать какая и почему; остальные всё равно завершились.

## 9. Чек-лист

- [ ] Ключевое (персонажи, враги, оружие, ключевой арт, сцены) — эшелон 1.
- [ ] Скачивать собираемся только фоновое/типовое, лицензия проверена.
- [ ] Список ассетов полный и закрытый (промпты, `name`, `out`, `engine`).
- [ ] Задачи сгруппированы по движку, а не чередуются.
- [ ] Для `mask`/`3d`/`upscale`/`recolor`/`edit` указан `from`/`image`/`images`
      на задачу выше или файл; для `edit` порядок референсов задаёт `<image1>`.
- [ ] `out` для всего, что должно лечь в игру по конкретному пути.
- [ ] 3D: `quality` не понижен без причины; `faces_3d` задан под размер на экране
      (5 000–20 000 для 2D), а не оставлен на дефолтных 700 000.
- [ ] 3D с важной спиной — multiview с `split_sheet.py` (равный масштаб).
- [ ] Длинный пак/3D — запуск с `--detach`; результат сверять по `files`.
- [ ] Известно, куда встанет результат после кропа/масштаба и чем проверено
      (`pagecheck.py`, `level_lint.py`).
