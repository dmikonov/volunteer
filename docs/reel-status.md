# Статусы рилс (ведёт ночная сборка)

| Дата | Тема | Файлы | Превью | Статус |
|---|---|---|---|---|
| Пн 19.10 | Смотри вперёд | reel_look_he.mp4, reel_look_en.mp4 | review/reel_look_*.mp4 | HE: ок Димы 18.10, ОПУБЛИКОВАН пробным 18.10 17:12 (media 18061159301795431, https://www.instagram.com/reel/Deo3nxbiQzZ/, graduation MANUAL). Повторно НЕ публиковать: 19.10 утром Дима сам переводит в профиль. EN: ждёт ок Димы |
| Вт 20.10 | Согнутые колени | reel_knees_he.mp4, reel_knees_en.mp4 | review/reel_knees_*.mp4 | собран 18.10 (v5, ревизор: готово), ждёт ок Димы |
| Ср 21.10 | Грести раньше (2 ИИ-кадра) | reel_paddle_he.mp4, reel_paddle_en.mp4 | review/reel_paddle_*.mp4 | собран 18.10 (v5, ревизор: готово), ждёт ок Димы |
| Чт 22.10 | Отбойное течение (rip) | reel_rip_he.mp4, reel_rip_en.mp4 | HE https://share.descript.com/view/kzHpRnSO1v8 , EN https://share.descript.com/view/y0q4NxpYf7p (Descript, unlisted) | собран 19.10 ночью (v3, слепой зритель: доработан контур течения и кадр с рукой), ждёт ок Димы. Интеграция заменена: прогноз → загрузка/разбор видео (21.10 уже прогноз, две одинаковые подряд нельзя). Мастер-файлы: Composio /mnt/files/reels/reel_rip_{he,en}.mp4 (HE 21.65 с, EN 22.28 с, -14.5 LUFS); HF-песочница 19.10 отвечает 402 Payment Required |
| без даты | 5 вещей до выхода в воду (HE-версия EN-рилса Demc-jyDzi6) | drafts tips/reel_beginners5_he.mp4 | review/reel_beginners5_he.mp4 | v2 18.10: пересобран из чистых исходников Coverr/Mixkit 1080p, подписи в стиле EN, голос F5-TTS Hebrew (голос 3 по выбору Димы, по фразам, лучший из 5 дублей), монтаж под голос. Ревизор: PASS. ОПУБЛИКОВАН пробным 18.10 21:00 по просьбе Димы (media 18021697727941162, https://www.instagram.com/reel/DepRuvpCPw7/, graduation MANUAL). Повторно НЕ публиковать. Сборка: tools/reel/dub/build_he.py + beginners5_he_v2.json |
| без даты | 5 вещей, вариант B (хук «מתחילים בגלישה?», 18 с) | out/reel_beginners5_he_B.mp4 (commit 2a508ae) | Composio sl/fLzGuNhdVm | 19.10: собран на GitHub Actions (бесплатно), голос F5 voice 3 с ручной огласовкой (הסטים=сетим, שעווה, ציון=циюн), ревизор: PASS. ОПУБЛИКОВАН пробным 19.10 17:00 по ок Димы (media 18240506956315997, https://www.instagram.com/reel/DerbCJGgTmJ/, graduation MANUAL). Повторно НЕ публиковать |
| без даты | 5 вещей EN, вариант B (хук «NEW TO SURFING? DON'T PADDLE OUT YET», 25.07 с) | out/reel_beginners5_en_B.mp4 (commit f4f8c54) | Composio sl/BJ9JBm8f7a | 19.10 (ревизор: PASS с 3-й сборки; интро = гребущие серферы, начало клипа white, без повтора кадра п.2): старый EN r31v11 (Demc-jyDzi6, 3 лайка) с новым интро 2.9 с из Coverr/Mixkit, голос тот же без «Nobody tells beginners this», хвост-петля заменена на новое начало. Сборка: GitHub Actions reel-en.yml, tools/reel/dub/ci/en/introB_en.py. ОПУБЛИКОВАН пробным 19.10 17:48 по ок Димы (media 17988310112874519, https://www.instagram.com/reel/Dergf32kx5m/, graduation MANUAL). Повторно НЕ публиковать |
| Пт 23.10 | Пена не только для первого дня (все кадры сёрфинга ИИ) | reel_foam_he.mp4, reel_foam_en.mp4 (out/ci/foam/, commit cf09bdf) | HE https://share.descript.com/view/mWQKhO7gjR4 , EN https://share.descript.com/view/NXev6Pzxocy (Descript, unlisted); raw: https://raw.githubusercontent.com/dmikonov/volunteer/cf09bdf5774444cbfb401a7754a41fd981c35e52/out/ci/foam/foam_{he,en}/prev.mp4 | собран 20.10 ночью на GitHub Actions (v9 после слепого зрителя и ревизора), ждёт ок Димы. HE 19.84 с, EN 18.50 с, -14.5 LUFS. Интеграция: ИИ-тренер (кнопка «שאלו את המאמן» / «Ask the coach», записи 28.09 15:24 и 12.10). Подписи: docs/captions-23oct.md. Мастер для публикации: raw-ссылка на reel_foam_{he,en}.mp4 того же коммита |

## Клипы по рилсам (не повторять в течение недели)
v3 (18.10, после ревизора): реальные клипы 17.10 не используем (повтор с «Как падать» v11 и техника в кадре не совпадала с советом). Все кадры сёрфинга сгенерированы (Z-Image Turbo + Wan 2.2), /s17/gen2/.
| Рилс | Сгенерированные |
|---|---|
| 19.10 look | l_down, l_nose, l_chin, l_along, l_along2, l_turn, l_turn2, l_recap |
| 20.10 knees | k_stiff, k_low, k_center, k_arms (gen2), k_arms (gen, FLUX) |
| 21.10 paddle | p_under, p_start, p_long, p_catch, p_ride |
| 22.10 rip | r_hook, r_wide, r_watch, r_stay, r_par, r_hand2 (Z-Image Turbo + Wan 2.2, 19.10) |
| 23.10 foam | f_hook, f_prone, f_up, f_angle2, f_side2, f_back, f_walk (Z-Image Turbo + Wan 2.2, 20.10; сиды в tools/reel/gen/manifest_23oct.json); брак не взят: f_angle, f_angle3, f_side1 |
| 20.10 | Смотри вперёд v2 (переделка после провала пробного) | out/ci/look2/look2_{he,en}/reel_look2_*.mp4 (commit dbb70e4) | файлы в чате 20.10 14:24 | 10 раундов: слепой зритель + ревизор (мостик «ככה מתקנים / 3 צעדים», новые клипы g_level, g_lift, удалена заглушка лиша, луп на кадр 0, карточки по кадрам склеек). Ок Димы 20.10 14:24. ОПУБЛИКОВАН пробным 20.10 14:26, MANUAL: HE https://www.instagram.com/reel/DetuI1cCll0/ (18128907451870681), EN https://www.instagram.com/reel/DetuJefD0db/ (18372508357211493). Открыто: вставка приложения у слепого зрителя = точка ухода; возраст сёрфера 25+ проверить |

## С 21.10: HE и EN разные концепты (EN по docs/en-concept.md, пересобраны 21.10 ночью, GitHub Actions)
| Дата | Аккаунт | Тема | Файлы | Превью | Статус |
|---|---|---|---|---|---|
| Ср 21.10 | HE | Колени согнуты | reel_knees_he.mp4 (v5, 18.10, старая схема: без плашки «טיפ יומי», без анонса) | https://huggingface.co/datasets/dmikonov/surftribe-gen-inputs/resolve/main/review/reel_knees_he.mp4 | ждёт ок Димы |
| Ср 21.10 | EN | Knees, Daily fix #1 | out/ci/knees_en2/reel_knees_en2.mp4 (25c5524) | https://raw.githubusercontent.com/dmikonov/volunteer/25c55249fbfc9f86b06e0f55ed53a9bca85b0f90/out/ci/knees_en2/prev.mp4 | собран 21.10 ночью, 22.08 с, слепой зритель 8/7/5/7, ждёт ок Димы |
| Чт 22.10 | EN | Rip current, Daily fix #2 | out/ci/rip_en2/reel_rip_en2.mp4 (e7679d5) | https://raw.githubusercontent.com/dmikonov/volunteer/e7679d544144cd3eecc361fe6f7710dd57425372/out/ci/rip_en2/prev.mp4 | собран 21.10 ночью, 24.88 с, слепой зритель 8/6/4/6, ждёт ок Димы. HE 22.10: прежний (выше) |
| Пт 23.10 | EN | Foam, Daily fix #3 | out/ci/foam_en2/reel_foam_en2.mp4 (3139990) | https://raw.githubusercontent.com/dmikonov/volunteer/31399901e7ec234161b2e04f484a476f48b17559/out/ci/foam_en2/prev.mp4 | собран 21.10 ночью, 22.08 с, слепой зритель 6/7/5/6, ждёт ок Димы. HE 23.10: прежний (выше) |
| Сб 24.10 | HE | Флаги на пляже, טיפ יומי #4 | out/ci/flags_he/reel_flags_he.mp4 (87a3ccb) | https://raw.githubusercontent.com/dmikonov/volunteer/87a3ccb8a848a5256091c4b4ce649d73ff83fc0d/out/ci/flags_he/prev.mp4 | собран 21.10 ночью, 20.69 с, голос F5 голос 3, слепой зритель 5/8/6/7, ждёт ок Димы |
| Сб 24.10 | EN | Biggest wave in the set isn't yours, Daily fix #4 | out/ci/sets_en/reel_sets_en.mp4 (d57b32f) | https://raw.githubusercontent.com/dmikonov/volunteer/d57b32fbd5222151584f89a73d51f2ab31dc1adc/out/ci/sets_en/prev.mp4 | собран 21.10 ночью, 23.34 с, слепой зритель 6/6/4/6, ждёт ок Димы |
Подписи: docs/captions-21-22oct-en2.md (EN 21-22.10), docs/captions-23oct.md (EN обновлён), docs/captions-24oct.md (HE+EN). Мастер для публикации: raw-ссылка на reel_*.mp4 того же коммита.
Клипы 21.10 (не повторять неделю): knees kn_*, rip rp_*, sets s_*, flags fl_* (все Z-Image Turbo + Wan 2.2).

## 21.10 днём: решения Димы и новый порядок
- Дизайн старых рилсов отклонён («отвратительный»), сгенерированное видео тоже. Новый стиль текста v2 утверждён: claude/reel-text-style-v2.md (ov_png.py style v2, коммит 136d0eb).
- Новый способ клипов: Z-Image 864x1536 (камера чуть сверху, палуба видна) → Wan 2.2 4 с 8 шагов → SeedVR2 1.5x → 1080x1920. Квота ZeroGPU PRO: около 12 вызовов Wan в день, это 2-4 годных клипа.
- Все рилсы выше (EN 21-24.10, HE флаги 24.10) собраны в старом дизайне и на старых клипах: НЕ публиковать, пересобирать в v2.
- Колени перенесены на Чт 22.10 (выбор Димы): knees_en3 (style v2), клипы out/ci/knees3/gen/ (kn3_low готов; stiff/ride/center/arms генерируются ночью 22.10 после сброса квоты около 01:00, промпты tools/reel/gen/kn3_prompts.txt). Остальная очередь сдвигается на день.

## 22.10 ночью: колени заново по рецепту (claude/reel-watchability.md)
| Дата | Аккаунт | Тема | Файлы | Превью | Статус |
|---|---|---|---|---|---|
| Чт 22.10 | EN | Knees «small bump», Daily fix | out/ci/knees_bump_en/reel_knees_bump_en.mp4 (c39b8b8) | https://raw.githubusercontent.com/dmikonov/volunteer/c39b8b8935925844252f41b4b7bea3c4a5c30cdc/out/ci/knees_bump_en/prev.mp4 | собран 22.10 ночью, стиль v2. Ок Димы 22.10 22:31. ОПУБЛИКОВАН пробным 22.10 22:34 по просьбе Димы «сейчас» (SS_PERFORMANCE, вне графика слотов), media 17979909848915810, https://www.instagram.com/reel/DezvpTqEx9p/. Повторно НЕ публиковать. knees_en3 («Stop standing tall») отклонён Димой 21.10, не публиковать |
| Чт 22.10 | HE | ברכיים, גל קטן מפיל | out/ci/knees_bump_he/reel_knees_bump_he.mp4 (c39b8b8) | https://raw.githubusercontent.com/dmikonov/volunteer/c39b8b8935925844252f41b4b7bea3c4a5c30cdc/out/ci/knees_bump_he/prev.mp4 | собран 22.10 ночью, F5 голос 3. Ок Димы 22.10 22:31. ОПУБЛИКОВАН пробным 22.10 22:33 по просьбе Димы «сейчас» (SS_PERFORMANCE), media 18632307262047208, https://www.instagram.com/reel/DezvjBNFFEG/. Повторно НЕ публиковать |
Подписи: docs/captions-22oct-bump.md. Клипы: assets/knees4/ (kb_A1, kb_A3, kb_B1, kb_B2, kb_B4, kb_end; брак не взят: kb_A2, kb_B3, kb_A5), стартовый кадр Z-Image seed 221022. Интеграция: разбор, повтор GAL с углом колена (запись 12.10, 55.8-58.8 с).
Запас 23-25.10 пуст: все прежние версии в старом дизайне (не публиковать). D+3 (25.10) этой ночью не собран, см. сообщение Диме. Заготовки для «sets» (25.10 EN): assets/sets5/st_set1.mp4 (сет из 2 волн, годен 0-3.3 с), st_lineup.mp4 (райдер едет, остальные сидят, годен 0-2.7 с), st_small.mp4 (новичок на маленькой волне, люди на фоне исчезают: брать только с кропом).

## 23.10 ночью: собран запас 24-26.10 (раздел I чек-листа, стиль v2, GitHub Actions)
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Сб 24.10 | HE | Пена: не грести сразу за линию, вставать в пене | out/ci/foam4_he/reel_foam4_he.mp4 (1f46a14), 27.84 с | https://raw.githubusercontent.com/dmikonov/volunteer/1f46a149451f628bfe27b311eac0c1bb1511a620/out/ci/foam4_he/prev.mp4 | без строки | разбор, повтор со скелетом и углами (запись 28.09 15:24) | собран 23.10 ночью, слепой зритель 5/7/5/5 (лайк слабый да, сохранил бы: скорее нет, переслал бы: да), ждёт ок Димы |
| Сб 24.10 | EN | Whitewater: stay in the foam | out/ci/foam4_en/reel_foam4_en.mp4 (1f46a14), 27.68 с | https://raw.githubusercontent.com/dmikonov/volunteer/1f46a149451f628bfe27b311eac0c1bb1511a620/out/ci/foam4_en/prev.mp4 | без строки | разбор, «The main thing to fix» (запись 12.10, 17 с) | собран 23.10 ночью, слепой зритель 6/7/6/6 (лайк да, сохранил бы: может быть, переслал бы: да), ждёт ок Димы |
| Вс 25.10 | HE | Флаги на пляже (Угадай) | out/ci/flags5_he/reel_flags5_he.mp4 (1741719), 28.20 с | https://raw.githubusercontent.com/dmikonov/volunteer/1741719d9ee4621e0b5f06a095997ee36788b1b9/out/ci/flags5_he/prev.mp4 | со строкой | кнопка «שאלו את המאמן» (мягкая подводка) | собран 23.10 ночью, слепой зритель 7/8/6/6 (лайк да, сохранил бы: скорее да, переслал бы: скорее нет), ждёт ок Димы |
| Вс 25.10 | EN | Which wave in the set is yours | out/ci/sets5_en/reel_sets5_en.mp4 (1741719), 29.56 с | https://raw.githubusercontent.com/dmikonov/volunteer/1741719d9ee4621e0b5f06a095997ee36788b1b9/out/ci/sets5_en/prev.mp4 | со строкой | разбор, «Where you rode the wave» | собран 23.10 ночью, слепой зритель 5/6/5/6 (лайк слабый да, сохранил бы: нет), ждёт ок Димы |
| Пн 26.10 | HE | Море после дождя (Б03) | out/ci/rain_he/reel_rain_he.mp4 (1f46a14), 27.68 с | https://raw.githubusercontent.com/dmikonov/volunteer/1f46a149451f628bfe27b311eac0c1bb1511a620/out/ci/rain_he/prev.mp4 | без строки | прогноз, недельные столбики | собран 23.10 ночью, слепой зритель 7/8/6/6 (лайк да, сохранил бы: да, переслал бы: да), ждёт ок Димы |
| Пн 26.10 | EN | Tide changes your spot (М21) | out/ci/tide_en/reel_tide_en.mp4 (1f46a14), 30.57 с | https://raw.githubusercontent.com/dmikonov/volunteer/1f46a149451f628bfe27b311eac0c1bb1511a620/out/ci/tide_en/prev.mp4 | без строки | прогноз, плитки волна/период/свелл/ветер | собран 23.10 ночью, слепой зритель 5/6/4/6 (лайк: может быть, сохранил бы: нет), ждёт ок Димы |
Подписи: docs/captions-24-25oct.md, docs/captions-26oct.md. Музыка: 24 и 26 mixkit-48, 25 mixkit-83 (23.10 rip = mixkit-83). Клипы: d24/gen (f4_*), d25/gen (fl5_*), d26/gen (rn_*, td_watch, st_*). Не повторять неделю.
23.10 (rip v3) собирается в вечерней сессии с Димой, статус там; ночная сборка его не трогала и не публиковала.

## 23.10 ночью: отбойное течение заново (rip3, рецепт reel-watchability + раздел I чек-листа)
Старые rip (HE 19.10, EN rip_en2 21.10) отклонены Димой: НЕ публиковать.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Статус |
|---|---|---|---|---|---|---|
| Пт 23.10 | HE | Отбойное течение (новая версия) | out/ci/rip3_he/reel_rip3_he.mp4 (cd254c7), 34.64 с | https://raw.githubusercontent.com/dmikonov/volunteer/cd254c71de1474c07f79fb29149f72d8c7cdcd35/out/ci/rip3_he/prev.mp4 | T1: со строкой | ждёт ок Димы |
| Пт 23.10 | EN | Отбойное течение (новая версия) | out/ci/rip3_en/reel_rip3_en.mp4 (cd254c7), 32.84 с | https://raw.githubusercontent.com/dmikonov/volunteer/cd254c71de1474c07f79fb29149f72d8c7cdcd35/out/ci/rip3_en/prev.mp4 | T1: со строкой | ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/cd254c71de1474c07f79fb29149f72d8c7cdcd35/out/ci/rip3_{he,en}/reel_rip3_{he,en}.mp4. Подписи: docs/captions-23oct-rip.md.
По данным API (ночная проверка 24.10): оба rip3 ОПУБЛИКОВАНЫ 23.10 в 11:12 по Израилю (вечерняя/дневная сессия с Димой). HE https://www.instagram.com/reel/De1GbVQoI1B/ (18117221096091739), EN https://www.instagram.com/reel/De1Gcv8lGH0/ (18108921401239138). Повторно НЕ публиковать. T1: со строкой. EN в тесте слотов: «вне теста».
Кадры течения настоящие: Pexels 38005980, 31663047, 33731641 (David Pickup), 8713107 (Taryn Elliott) -> out/ci/rip3/gen/st_rip1-3, st_big (prep). Кольцо и стрелки нарисованы по трекингу (tools/reel/gen/rip3_render*.py). Сёрфер один и тот же: Z-Image Turbo seed 231023/231031 + Wan 2.2 14B (Upsampler): r3_watch, r3_float, r3_paddle2, r3_arm2, r3_out (7 вызовов Wan, брак не взят: r3_paddle после 1.3 с, r3_arm другой человек).
Интеграция: прогноз, карточка «высота волны» крупно (forecast_{en,he}_height). Голос: HE F5 голос 3, EN Edge AndrewMultilingual +4%. Музыка mixkit-83. Слепой зритель (r11): EN 7/7/7/7, лайк да, сохранить да; HE 8/8/6/7, лайк да, сохранить да.

## 25-27.10: рилсы вне ночной сборки (найдены по API 28.10, в этот файл раньше не записаны)
HE 26.10 00:23 «די להילחם בקצף» (канал) https://www.instagram.com/reel/De7qfN_jlGu/ ; HE 26.10 23:32 «48 שעות אחרי הגשם» https://www.instagram.com/reel/De-Jb3XD_On/ ; EN 26.10 09:58 «Stop fighting the whitewater» https://www.instagram.com/reel/De8sVNvilFw/ ; EN 27.10 19:29 «What our AI sees» https://www.instagram.com/reel/DfASansG8P1/ . Повторно НЕ публиковать. Ночные сборки 25-27.10 следов в репо не оставили; запас 29-31.10 пуст.

## 28.10 ночью: «Не бросай доску» (Б04), только настоящие кадры Pexels
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Ср 28.10 | HE | מכירים את זה? הגלשן עף עליכם | out/ci/drop_he/reel_drop_he.mp4 (231c475f77b3c8f9467d82c2d9121aed3c8d886d), 30.44 с | https://raw.githubusercontent.com/dmikonov/volunteer/231c475f77b3c8f9467d82c2d9121aed3c8d886d/out/ci/drop_he/prev.mp4 | без строки | кнопка «שאלו את המאמן» (мягкая подводка, реальный экран с кольцом) | собран 28.10 ночью (r6), слепой зритель r5: 7/5/3/6, лайк «может быть», сохранил бы: нет. Ждёт ок Димы |
| Ср 28.10 | EN | Sound familiar? Your board flies at you | out/ci/drop_en/reel_drop_en.mp4 (231c475f77b3c8f9467d82c2d9121aed3c8d886d), 35.64 с | https://raw.githubusercontent.com/dmikonov/volunteer/231c475f77b3c8f9467d82c2d9121aed3c8d886d/out/ci/drop_en/prev.mp4 | без строки | «Ask the coach» (то же) | собран 28.10 ночью (r6), слепой зритель r5: 7/5/3/6. Ждёт ок Димы. Слот по тесту: k=6, дневной около 14:15 |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/231c475f77b3c8f9467d82c2d9121aed3c8d886d/out/ci/drop_{he,en}/reel_drop_{he,en}.mp4. Подписи: docs/captions-28oct.md. Музыка mixkit-83. Клипы (не повторять неделю): Pexels 7938440, 7938113, 7938442, 7938446 (один мужчина, красная софт-доска), 7425578, 7425581; out/ci/d28/review/resolved.txt.

## 29.10 ночью: «Дроп-ин: чья волна» (Э01), только настоящие кадры (Mixkit, Pexels)
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Чт 29.10 | HE | מיתוס: הגל שייך למי שקם ראשון | out/ci/dropin_he/reel_dropin_he.mp4 (41bfdcb0309a01b3616cef5504cbe688f46d5f91), 25.36 с | https://raw.githubusercontent.com/dmikonov/volunteer/41bfdcb0309a01b3616cef5504cbe688f46d5f91/out/ci/dropin_he/prev.mp4 | со строкой | повтор волны «צפייה חוזרת בגלישה» (мягкая подводка, запись 28.09 15:24) | собран 29.10 ночью (r9), слепой зритель r8: 6/7/5/6, лайк «может быть», сохранил бы: нет. Ждёт ок Димы |
| Чт 29.10 | EN | Myth: the wave belongs to whoever stands up first | out/ci/dropin_en/reel_dropin_en.mp4 (41bfdcb0309a01b3616cef5504cbe688f46d5f91), 35.12 с | https://raw.githubusercontent.com/dmikonov/volunteer/41bfdcb0309a01b3616cef5504cbe688f46d5f91/out/ci/dropin_en/prev.mp4 | со строкой | Ride Replay (запись 12.10, 45 с) | собран 29.10 ночью (r9), слепой зритель r8: 5/7/4/6, лайк «может быть», сохранил бы: нет. Ждёт ок Димы. Слот по тесту: k=7, ночной около 22:15 |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/41bfdcb0309a01b3616cef5504cbe688f46d5f91/out/ci/dropin_{he,en}/reel_dropin_{he,en}.mp4. Подписи: docs/captions-29oct.md. Музыка mixkit-48 (drop 28.10 = mixkit-83). Клипы (не повторять неделю): Mixkit 1074, 1127, 1128; Pexels 856422, 7938440 (9.0-10.1 с, тот же удар доской, что в drop 28.10: если оба выйдут на одной неделе, это повтор). T1: dropin «со строкой», drop 28.10 «без строки».
Запас 30.10, 31.10 и 01.11 пуст. 01.11 (HE гидрик зимой, EN ботинки и капюшон) не собран: факты про снаряжение Дима подтверждает до сборки (п. 52), таблицы гидриков нет.

## 30.10 ночью: «Как снять друга» HE (В01) и запас 02.11
EN-тема 30.10 («The distance is») уже вышла 29.10 в 10:24 вне ночной сборки (https://www.instagram.com/reel/DfEdpqeCjFz/), второй EN на эту тему не собирал. HE 29.10 вне ночной сборки вышел «קלוז אאוט» (https://www.instagram.com/reel/DfEZSDMjHJf/).
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Пт 30.10 | HE | גם אני חשבתי שהטלפון מצלם גרוע (как снять друга) | out/ci/film_he/reel_film_he.mp4 (d27b7b2c1d1a32a293953a4f4322e9c861326a2c), 30.21 с | https://raw.githubusercontent.com/dmikonov/volunteer/d27b7b2c1d1a32a293953a4f4322e9c861326a2c/out/ci/film_he/prev.mp4 | без строки | повтор волны с углом и оценкой (запись 28.09 15:24, 17.6 с) | собран 30.10 ночью (r10), слепой зритель r9: 6/6/5/6, лайк «скорее нет», сохранил бы: нет, переслал бы: слабое да (r10 после него: в хуке сверху весь широкий кадр, сёрфер точкой). Ждёт ок Димы |
| Пт 30.10 | EN | слот k=8 (день, около 14:15) | | | | | своего рилса нет (тема вышла 29.10); в слот уйдёт dropin_en или drop_en, если Дима даст ок |
| Пн 02.11 | EN | Chest up when paddling (Т110) | out/ci/chest_en/reel_chest_en.mp4 (ec10a8b4d79d35021395e2a24ca32ccfbde076ae), 32.26 с | https://raw.githubusercontent.com/dmikonov/volunteer/ec10a8b4d79d35021395e2a24ca32ccfbde076ae/out/ci/chest_en/prev.mp4 | со строкой | кнопка Ask the coach | ЧЕРНОВИК, Диме к публикации не предлагается: слепой зритель 4/5/3/4 (в стоке нет плоской позы с того же ракурса, контраст не виден) |
| Пн 02.11 | HE | Утро или день (М03) | | | | | не собран: нет настоящих кадров «гладкое утро / ветреный день» на одном пляже, факты про ветер ⚑ ждут Диму |
Мастер для публикации HE: https://raw.githubusercontent.com/dmikonov/volunteer/d27b7b2c1d1a32a293953a4f4322e9c861326a2c/out/ci/film_he/reel_film_he.mp4 . Подписи: docs/captions-30oct.md. Музыка mixkit-48 (film), mixkit-83 (chest). Клипы (не повторять неделю): Pexels 4782485, 4782364 (Taryn Elliott), Mixkit 15845; ИИ: fm_film/fm_film2/fm_board (Z-Image 301030/301032/301031 + Wan 2.2); chest: Pexels 8155537, 8154896, 8154903, 8154483, 8155541, ИИ ch_err16 (301102).
Запас: 31.10 и 01.11 пусты (31.10 HE «первая доска», EN «Stop splashing»; 01.11 ждёт таблицу гидриков). Ждут ок: drop 28.10, dropin 29.10, film_he 30.10.

## 31.10 ночью (найдено 01.11: сборка прошлой ночи не записала статус): Club 03.11 и splash_en 31.10
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Вт 03.11 | HE | SurfTribe Club для инструкторов (נחשו כמה זמן...) | out/ci/club_he/reel_club_he.mp4 (b7db532aa30761a7851644bcf99d11c16b616a13), 29.72 с | https://raw.githubusercontent.com/dmikonov/volunteer/b7db532aa30761a7851644bcf99d11c16b616a13/out/ci/club_he/prev.mp4 | со строкой | Club: съёмка, оценка, заметка, список (записи 29.09) | собран 31.10 ночью (r2). Слепой зритель 01.11 (без звука, только картинка): 5/5/3/7, лайк «может быть», сохранил бы: нет; уход на 16 с (экран оценки стоит 14-21 с). Ждёт ок Димы |
| Вт 03.11 | EN | SurfTribe Club for coaches (Guess how long...) | out/ci/club_en/reel_club_en.mp4 (b7db532...), 29.21 с | https://raw.githubusercontent.com/dmikonov/volunteer/b7db532aa30761a7851644bcf99d11c16b616a13/out/ci/club_en/prev.mp4 | без строки | то же | собран 31.10 ночью (r2). Слепой зритель 01.11: 6/6/5/7, лайк/сохранить «может быть»; уход на 16 с. Ждёт ок Димы. Слот по тесту: k=12, дневной около 14:15 |
| Сб 31.10 | EN | Stop splashing (Т1xx) | out/ci/splash_en/reel_splash_en.mp4 (b7db532...), 29.93 с | https://raw.githubusercontent.com/dmikonov/volunteer/b7db532aa30761a7851644bcf99d11c16b616a13/out/ci/splash_en/prev.mp4 | без строки | Ask the coach | собран 30-31.10 ночью (r1), слепым зрителем не проверен. Дата прошла; тизер в конце «Tomorrow: booties and a hood» (01.11 не собран): перед выходом тизер менять. Ждёт ок Димы |
Подписи: docs/captions-01nov.md (Club). Музыка: club mixkit-83, splash mixkit-48.

## 01.11 ночью: «זפת על הרגליים» HE 04.11 (Л01); EN 04.11 и 01.11 не собраны
- HE 01.11 (гидрик зимой) и EN 01.11 (ботинки и капюшон): не собраны, ждут факты Димы (таблица гидриков, п. 52).
- EN 04.11 «Вес на передней ноге / standing on the tail» (Т117): не собран. В бесплатном стоке (Pexels Kampus 815xxxx, Mixkit) нет езды стоя, только гребля; урок 30.10: технике «так / не так» нужна своя съёмка. EN-тема 05.11 (период важнее высоты) уже вышла 31.10 («Two forecasts»), поэтому менять местами не с чем.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Ср 04.11 | HE | זפת על הרגליים? לא צריך טרפנטין, מספיק שמן | out/ci/tar_he/reel_tar_he.mp4 (92ffd7b50a6bcfb1f3c22596fa478cba8dbe4bf1), 31.36 с | https://raw.githubusercontent.com/dmikonov/volunteer/92ffd7b50a6bcfb1f3c22596fa478cba8dbe4bf1/out/ci/tar_he/prev.mp4 | без строки | кнопка «שאלו את המאמן» поверх кадра (мягкая подводка; текст кнопки около 38 px) | собран 01.11 ночью (r9). Слепые зрители (5 разных, r2-r9): 8/6/5/6, 6/7/4/5, 7/8/5/6, 7/8/5/6, 7/6/5/6, 6/7/5/6; общая 6-6.5, лайк да/может быть, сохранить да/может быть. До 8 не дотянул: ИИ-стопа меняет вид между кадрами, нужна своя съёмка одной стопы. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/92ffd7b50a6bcfb1f3c22596fa478cba8dbe4bf1/out/ci/tar_he/reel_tar_he.mp4 . Подписи: docs/captions-01nov.md. Музыка mixkit-48 (club 03.11 = mixkit-83). ИИ: tr_hook 11043, tr_gas 11048, tr_red 11050, tr_oil 11049, tr_pour 11046, tr_wipe 11047, tr_clean 11051 (Z-Image Turbo + Wan 2.2); настоящие: Mixkit 1064 (сёрфер выходит из воды), экран прогноза HE. Клипы не повторять неделю.
Запас после этой ночи: 02.11 пуст (HE вышел 30.10 вне сборки, EN chest_en черновик), 03.11 Club HE+EN ждёт ок, 04.11 HE ждёт ок, EN 04.11 не собран.

## 04.11 ночью: запас 07.11 (HE шторм Б05, EN новый спот Э08), только настоящие кадры Mixkit
Ночные сборки 02.11 и 03.11 следов в репо не оставили. 03.11 вне ночной сборки вышли HE и EN про воск (DfS1soLkeMX, DfSuzbMERx8).
EN 07.11 по плану был Б10 «падать плашмя на мелком»: снят, это повтор EN «Stop diving» 18.10. Взята тема Э08 из плана 16.11.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Сб 07.11 | HE | סערה בים? כולם חושבים שזה גלים טובים (первый зимний шторм, 3 признака + ждать 2 дня) | out/ci/storm_he/reel_storm_he.mp4 (037aeb3d4789149f1cf653b8d9df107b4e6160b8), 34.84 с | https://raw.githubusercontent.com/dmikonov/volunteer/037aeb3d4789149f1cf653b8d9df107b4e6160b8/out/ci/storm_he/prev.mp4 | со строкой | прогноз: недельные столбики, красные дни в рамке «לא נכנסים» | собран 04.11 ночью (r7). Слепые зрители r2-r7: 6/5/4/6, 6/7/5/6, 5/6/4/5, 6/7/5/6, 6/7/5/6, 6/7/5/6; лайк «может быть», сохранил бы «может быть / скорее нет». До 8 не дотянул: сток из разных стран, нет «до / после» одного израильского пляжа, признак «молния» очевиден. Ждёт ок Димы |
| Сб 07.11 | EN | Locals get every wave? (new spot: watch 10 min, sit on the shoulder, waves they let go + say hi) | out/ci/locals_en/reel_locals_en.mp4 (a1a9c322b057639047bef8e0277f747f3e124bbd), 32.32 с | https://raw.githubusercontent.com/dmikonov/volunteer/a1a9c322b057639047bef8e0277f747f3e124bbd/out/ci/locals_en/prev.mp4 | со строкой | Ask the coach (мягкая подводка, запись 12.10, стоп-кадр кнопок) | собран 04.11 ночью (r9). Слепые зрители r2-r8: 6/6/5/6, 6/6/4/6.5, 5/7/4/6, 6/7/5/6; лайк «может быть», сохранил бы «может быть». r9 после последнего зрителя: итог-карточка и просьба до приложения, кольцо YOU на сёрфере. Голос Edge Andrew -10%, строка «Save this one...» быстрая (4.4 слова/с). Слот по тесту: k=16, дневной около 14:15. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/037aeb3d4789149f1cf653b8d9df107b4e6160b8/out/ci/storm_he/reel_storm_he.mp4 и https://raw.githubusercontent.com/dmikonov/volunteer/a1a9c322b057639047bef8e0277f747f3e124bbd/out/ci/locals_en/reel_locals_en.mp4 . Подписи: docs/captions-04nov.md. Музыка: storm mixkit-83, locals mixkit-48 (tar 04.11 = mixkit-48).
Клипы (не повторять неделю): HE Mixkit 17877, 45239, 48855, 47948, 48527, 36833, 1076; EN Mixkit 1074, 1127, 1070, 1069, 1128, 1076. ИИ-кадров нет.
Запас после этой ночи: 04.11 HE tar_he ждёт ок (EN 04.11 нет), 05.11 и 06.11 пусты, 07.11 HE+EN ждут ок.

## 05.11 ночью: HE 05.11 «как читать прогноз» (Б/М, план 16) и EN 08.11 «разминка 5 минут» (Ф01, перенесена с 10.11)
Утром 05.11 (сборка в 00:47 по Израилю) ветка surftribe-media была пустой: коммит задачи Story ba87704 (04.11 18:43 UTC) оставил в дереве только forecast_posts. Восстановлено коммитом c174740.
EN 05.11 (М04 «период важнее высоты») не собирался: тема вышла 31.10 («Two forecasts»). HE 08.11 (Т «нос уходит под воду») не собран: в бесплатном стоке нет взлёта с носом под водой с одного ракурса (урок 30.10), предложена замена на 12.11 «считать сеты».
EN 08.11 по плану был Т108 «поп-ап через колено»: в стоке нет поп-апа, взята тема Ф01 «разминка 5 минут» из плана 10.11.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Чт 05.11 | HE | האמת? הגובה של הגל כמעט לא משנה (זמן גל, רוח, גובה) | out/ci/forecast_he/reel_forecast_he.mp4 (84316887a70cd3b490f2839d12d36c1836e7870c), 29.85 с | https://raw.githubusercontent.com/dmikonov/volunteer/84316887a70cd3b490f2839d12d36c1836e7870c/out/ci/forecast_he/prev.mp4 | без строки | прогноз: плитки «רוח» (אופשור) и «גובה גל» x2, внутри шагов | собран 05.11 ночью (r6). Слепой зритель r2 6/5/4/6, r3 6/7/7/7, r5 6/7.5/7/7.5: лайк да, сохранил бы «скорее да», переслал бы «может быть». До 8 не дотянул: хук «тот же метр» на стоке из двух разных мест, плитки приложения на тёмном фоне. Ждёт ок Димы |
| Вс 08.11 | EN | You skip the warm-up and run straight in? (5-minute warm-up) | out/ci/warmup_en/reel_warmup_en.mp4 (84316887a70cd3b490f2839d12d36c1836e7870c), 28.42 с | https://raw.githubusercontent.com/dmikonov/volunteer/84316887a70cd3b490f2839d12d36c1836e7870c/out/ci/warmup_en/prev.mp4 | без строки | разбор: карточка упражнения на суше «Film one wave, see what to train» (запись 26.09, 18 с) | собран 05.11 ночью (r7). Слепой зритель r4 5/6/4/6, r5 5/6/4/6: лайк/сохранить «может быть». До 8 не дотянул: в воде и на песке разные люди (сток), упражнения не про руки, экран приложения про другое упражнение. Слот по тесту: k=17, ночной около 22:15. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/84316887a70cd3b490f2839d12d36c1836e7870c/out/ci/forecast_he/reel_forecast_he.mp4 и https://raw.githubusercontent.com/dmikonov/volunteer/84316887a70cd3b490f2839d12d36c1836e7870c/out/ci/warmup_en/reel_warmup_en.mp4 . Подписи: docs/captions-05nov.md. Музыка: forecast mixkit-83 (04.11 tar = mixkit-48), warmup (spec warmup_en.music).
Клипы (не повторять неделю): HE Mixkit 20889, 1070, 1127, 48824, 48525, 5016, 1220 (1070 и 1127 есть и в EN locals 07.11, другой аккаунт); EN Pexels 6299679, 6299681, 6299684, 8154903, 8154896, 8155541. ИИ-кадров нет.
Запас после этой ночи: 05.11 HE ждёт ок (EN 05.11 нет), 06.11 пуст, 07.11 HE+EN ждут ок, 08.11 EN ждёт ок, HE 08.11 не собран.

## 06.11 ночью: HE 06.11 «ключи» (Л02) и HE 09.11 «уши зимой» (Ф02, вместо «аренда или своя доска»)
Сборка 06.11 в 00:47 по Израилю. Сегодняшний рилс (06.11) не был собран: собран этой ночью, ок Димы нужен до публикации. EN 06.11 (Т105 «нос уходит под воду») не собран: в бесплатном стоке нет взлёта с носом под водой с одного ракурса. D+3 09.11: HE тема «аренда или своя доска» и EN «первая доска: объём» это снаряжение, факты ⚑ Дима подтверждает до сборки, поэтому HE 09.11 взята тема Ф02 «уши зимой» из плана 11.11 (её факты тоже ⚑, вынесены «подтверди»), EN 09.11 не собран.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Пт 06.11 | HE | המפתח על הגלגל? זה המקום הראשון שגנבים בודקים (2 способа: кодовая коробка для обычного ключа, брелок и телефон у друга) | out/ci/keys_he/reel_keys_he.mp4 (ee08a417512b108b553ddd68dca110ce0e6a1227), 27.56 с | https://raw.githubusercontent.com/dmikonov/volunteer/ee08a417512b108b553ddd68dca110ce0e6a1227/out/ci/keys_he/prev.mp4 | со строкой | разбор: друг снимает, повтор волны с оценкой (запись 28.09 15:24, 17.6 с) | собран 06.11 ночью (r6). Слепые зрители r4 7/6/6/4, r5 7/6/5/4: переслал бы да/может быть, лайк может быть, сохранил бы может быть. До 8 не дотянул: ИИ-руки и кодовая коробка выглядят сгенерированными. Ждёт ок Димы |
| Пн 09.11 | HE | נשארים לכם מים באוזן אחרי כל סשן בחורף? (אוזן גולשים: אטמים לגלישה, כובע ניאופרן) | out/ci/ears_he/reel_ears_he.mp4 (e25b29832227593df2ec5e9a0c0a1634633f8e66), 28.80 с | https://raw.githubusercontent.com/dmikonov/volunteer/e25b29832227593df2ec5e9a0c0a1634633f8e66/out/ci/ears_he/prev.mp4 | без строки | прогноз: плитки «воздух / вода» крупно (запись прогноза HE, 27°C) | собран 06.11 ночью (r7). Слепые зрители r4 7/7/3/6, r5 7/6/5/4: переслал бы/лайк может быть, сохранил бы нет. До 8 не дотянул: ИИ-лица одного героя разные, беруши выглядят ненастоящими, 27°C на экране спорит с «холодной водой». Факты ⚑ ждут Диму. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/ee08a417512b108b553ddd68dca110ce0e6a1227/out/ci/keys_he/reel_keys_he.mp4 и https://raw.githubusercontent.com/dmikonov/volunteer/e25b29832227593df2ec5e9a0c0a1634633f8e66/out/ci/ears_he/reel_ears_he.mp4 . Подписи: docs/captions-06nov.md. Музыка mixkit-48 (оба; соседи 05.11 и 07.11 mixkit-83).
Клипы (не повторять неделю): keys ИИ ky_tyre 61101, ky_thief 61133, ky_worry/ky_calm 61108/61109, ky_lock 61107, ky_friend 61104 (Z-Image Turbo + Wan 2.2), настоящие Pexels 8713112, 8713104; ears ИИ er_hook 61121, er_ear 61131, er_towel 61126, er_plug 61124, er_hood 61123, настоящие Pexels 8713107, 8713106, 8713103. Брак не взят: ky_lock стартовые 61102, 61105 (кодовый замок на брелоке, сейф с логотипом), wetsuit-ключ 61103/61106, er_ride 61125 (ИИ-езда, снята после зрителя).
Запас после этой ночи: 06.11 HE ждёт ок (EN нет), 07.11 HE+EN ждут ок, 08.11 EN ждёт ок (HE нет), 09.11 HE ждёт ок (EN нет: ждёт факты Димы про первую доску).

## 07.11 ночью: 10.11 «разминка 5 минут» (Ф01) HE и EN, один человек из одной съёмки (Coverr, Мадейра)
Сегодня 07.11: HE storm_he и EN locals_en по-прежнему ждут ок Димы, ничего не опубликовано. EN locals_en при ок уйдёт в дневной слот около 14:15 (k=16).
EN 10.11 по плану тоже разминка; EN warmup_en (08.11, сток Pexels с разными людьми) остаётся в очереди, но тема та же: Диме предложено оставить один из двух EN.
HE 11.11: тизер в warmup_he обещает «как считать сеты» (М05 из плана 12.11), потому что Ф02 «уши» уже собрана на 09.11.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Вт 10.11 | HE | יורדים ישר למים בלי חימום? (3 упражнения на плечи, 5 минут) | out/ci/warmup_he/reel_warmup_he.mp4 (84b5d106f0d5f358d86040d611774a8d922d87e3), 26.36 с | https://raw.githubusercontent.com/dmikonov/volunteer/84b5d106f0d5f358d86040d611774a8d922d87e3/out/ci/warmup_he/prev.mp4 | со строкой | кнопка «שאלו את המאמן» поверх кадра (мягкая подводка, запись 28.09 15:24), список упражнений остаётся над кнопкой | собран 07.11 ночью (r6b). Слепые зрители r3 5/6/4/6, r5 6/6/4/5 (сохранил бы «скорее да»), r6b 5/5/4/6 (лайк/сохранить «может быть»). До 8 не дотянул: в стоке нет этого человека в воде (развязка = душ после сессии), все упражнения со спины и похожи. Ждёт ок Димы |
| Вт 10.11 | EN | Running straight in without a warm-up? | out/ci/warmup2_en/reel_warmup2_en.mp4 (84b5d106f0d5f358d86040d611774a8d922d87e3), 31.45 с | https://raw.githubusercontent.com/dmikonov/volunteer/84b5d106f0d5f358d86040d611774a8d922d87e3/out/ci/warmup2_en/prev.mp4 | со строкой | Ask the coach поверх кадра (запись 12.10), список над кнопкой | собран 07.11 ночью (r4 по коду, сборка r6b). Слепые зрители r1 4/6/5/6, r6b 4/6/4/6 (лайк/сохранить «может быть»). Голос Andrew -14%, 2.83 слова/с. До 8 не дотянул: то же, плюс подписи упражнений на 1 с отстают от движения. Слот по тесту: k=19, ночной около 22:15. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/84b5d106f0d5f358d86040d611774a8d922d87e3/out/ci/warmup_he/reel_warmup_he.mp4 и https://raw.githubusercontent.com/dmikonov/volunteer/84b5d106f0d5f358d86040d611774a8d922d87e3/out/ci/warmup2_en/reel_warmup2_en.mp4 (ВАЖНО: брать коммит 84b5d10; на вершине ветки EN перезаписан старой сборкой r4 с полосами). Подписи: docs/captions-07nov.md. Музыка: HE mixkit-48 (09.11 ears = mixkit-83), EN mixkit-48.
Клипы (не повторять неделю): Coverr 3024 (разминка), 6359 (спуск с доской), 9836 (душ), 6303 (у моря). ИИ-кадров нет.
Запас после этой ночи: 07.11 HE+EN ждут ок, 08.11 EN ждёт ок (HE нет), 09.11 HE ждёт ок (EN нет), 10.11 HE+EN ждут ок.

## 08.11 ночью: 11.11 «считать сеты» (М05) HE и EN, настоящие кадры Mixkit
Сегодня Вс 08.11: HE 08.11 (нос уходит под воду) не собран: в бесплатном стоке нет взлёта с носом под водой с одного ракурса (как и 07.11). EN 08.11 warmup_en ждёт ок Димы, при ок уйдёт в ночной слот около 22:15 (k=17). Ни одного ок с 23.10 нет, ничего не опубликовано.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Ср 11.11 | HE | איזה גל בסט הזה שלכם? (10 דקות סופרים מהחוף, יוצאים אחרי האחרון, בליינאפ לוקחים את האחרון) | out/ci/sets_he/reel_sets_he.mp4 (471b8e93948461187e0c3a7e725494bb74a51887), 26.32 с | https://raw.githubusercontent.com/dmikonov/volunteer/471b8e93948461187e0c3a7e725494bb74a51887/out/ci/sets_he/prev.mp4 | без строки | прогноз: плитка «זמן גל» крупно поверх того же пляжа, до просьбы | собран 08.11 ночью (r5). Слепые зрители r2 5/6/5/7, r3 5/7/5/6, r4 6/7/6/7 (лайк да, сохранил бы «скорее да»). До 8 не дотянул: в стоке нет кадра, где видно несколько линий сета и взятую последнюю волну; плитка периода читается как реклама. Ждёт ок Димы |
| Ср 11.11 | EN | Which wave in this set is yours? (10 min count, paddle out after the last, skip the first, take the last) | out/ci/sets_en/reel_sets_en.mp4 (471b8e93948461187e0c3a7e725494bb74a51887), 29.40 с | https://raw.githubusercontent.com/dmikonov/volunteer/471b8e93948461187e0c3a7e725494bb74a51887/out/ci/sets_en/prev.mp4 | без строки | то же, плитка PERIOD (EN) | собран 08.11 ночью (r6). Слепые зрители r2 6/6/5/7, r3 5/7/5/6, r4 6/7/6/7 (лайк да, сохранил бы да). Голос Andrew -12%, 2.73 слова/с. Слот по тесту: k=20, дневной около 14:15. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/471b8e93948461187e0c3a7e725494bb74a51887/out/ci/sets_he/reel_sets_he.mp4 и https://raw.githubusercontent.com/dmikonov/volunteer/471b8e93948461187e0c3a7e725494bb74a51887/out/ci/sets_en/reel_sets_en.mp4 . Подписи: docs/captions-08nov.md. Музыка mixkit-83 (10.11 = mixkit-48).
Клипы (не повторять неделю): Mixkit 1071, 38939, 38927, 38933, 51460. ИИ-кадров нет.
Запас после этой ночи: 08.11 EN ждёт ок (HE нет), 09.11 HE ждёт ок (EN нет), 10.11 HE+EN ждут ок, 11.11 HE+EN ждут ок.

## 09.11 ночью: 12.11 «последняя волна» (Ф13) HE и EN, настоящие кадры
Сегодня Пн 09.11: HE ears_he ждёт ок Димы, не опубликован. EN 09.11 не собран (нужны факты про первую доску). Ни одного ок с 23.10 нет.
HE 12.11 по тизеру sets_he была «сушка гидрика»: проверено 09.11, Z-Image не умеет гидрик наизнанку и сложенный на поясе (кадры показывают неверную технику: висит на плечах), сток не содержит сушки. Тема снята (пункт 44), взята Ф13. Тизер sets_he («מחר בבוקר, איך לא להרוס חליפה בייבוש») при выходе 11.11 надо менять. EN sets_en обещает «picking your last wave of the day»: совпало.
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Чт 12.11 | HE | עוד גל אחד ויוצאים? (פספסתם פעמיים, קמים לאט, גל קטן ויוצאים) | out/ci/lastwave_he/reel_lastwave_he.mp4 (729a9de817f8f59cc821ce20c8ea7a99480942ae), 25.92 с | https://raw.githubusercontent.com/dmikonov/volunteer/729a9de817f8f59cc821ce20c8ea7a99480942ae/out/ci/lastwave_he/prev.mp4 | со строкой | разбор: повтор волны с углом и оценкой (запись 28.09 15:24) | собран 09.11 ночью (r4). Слепые зрители r2 7/6/5/6, r4 6/7/5/7: лайк «скорее нет», сохранил бы «может быть». До 8 не дотянул: нет кадров позднего взлёта и усталого поп-апа. Ждёт ок Димы |
| Чт 12.11 | EN | One more wave and we're out? (late twice, slow pop-up, small wave to the sand) | out/ci/lastwave_en/reel_lastwave_en.mp4 (729a9de817f8f59cc821ce20c8ea7a99480942ae), 31.32 с | https://raw.githubusercontent.com/dmikonov/volunteer/729a9de817f8f59cc821ce20c8ea7a99480942ae/out/ci/lastwave_en/prev.mp4 | со строкой | разбор: экран «Weakest/What went wrong» (запись 12.10, 17 с) | собран 09.11 ночью (r4). Слепые зрители r2 7/6/5/7, r4 6/7/5/6: лайк «скорее нет», сохранить «может быть». Голос Andrew -22%, 3.14 слова/с (выше нормы 2.9). Слот: k=21, ночной около 22:15. Ждёт ок Димы |
Мастер: raw-ссылка reel_lastwave_{he,en}.mp4 того же коммита. Подписи: docs/captions-09nov.md. Музыка mixkit-48 (11.11 = mixkit-83).
Клипы (не повторять неделю): Pexels Kampus 7938443, 7938432, 7938104, 7938106; Mixkit 1076, 1127. Брак снят: Mixkit 1042 (женщина в бикини крупно сзади, не для рилса), p7938445 (ноги и задник доски). Настоящее падение: 1127 с 19.2 с.
Запас после этой ночи: 09.11 HE ждёт ок (EN нет), 10.11 HE+EN ждут ок, 11.11 HE+EN ждут ок, 12.11 HE+EN ждут ок.

## 10.11 ночью: 13.11 HE «гроза» (Б21) и EN «закат в ноябре» (Б18)
Сегодня Вт 10.11: HE warmup_he и EN warmup2_en ждут ок Димы, ничего не опубликовано. EN при ок уйдёт в ночной слот около 22:15 (k=19). Ни одного ок с 23.10 нет.
Темы плана 13.11 не собраны: HE «сколько стоит начать» ждёт цены Димы, EN «бассейн с волной» ⚑ (факты). Тизеры 12.11 обещают «из пены на зелёную волну»: в стоке нет поп-апа и езды новичка по стенке (пункт 44), тема не собрана. Перед выходом lastwave 12.11 тизеры менять (HE на грозу, EN на закат).
HE 14.11 по плану «сушка гидрика» снята 09.11; тизер thunder_he обещает «איפה להתחיל בחורף» (Сп01 из плана 16.11). EN тизер sunset_en обещает тему плана 14.11 (трим, «why you're slow once you're up»).
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Пт 13.11 | HE | שמעתם רעם? יוצאים מהמים, עכשיו (ישר לחוף, לא סככה ולא עמוד, אוטו, חצי שעה) | out/ci/thunder_he/reel_thunder_he.mp4 (85db772581455ef242b9c0baa3786f9458a80922) | https://raw.githubusercontent.com/dmikonov/volunteer/85db772581455ef242b9c0baa3786f9458a80922/out/ci/thunder_he/prev.mp4 | без строки | прогноз: недельные столбики, красные дни «לא נכנסים» (мягкая подводка) | собран 10.11 ночью (r5). Слепые зрители r3 7/7/4/3 (вставки поверх молнии читались как подделка, убраны), r4 7/7/5/5: переслал бы да, лайк/сохранить «может быть». До 8 не дотянул: ИИ-кадры сёрфера статичны, нет настоящей съёмки грозы над нашим пляжем. Ждёт ок Димы |
| Пт 13.11 | EN | Sunset session in November? (sun on the water, lost your buddy, surprised by a set) | out/ci/sunset_en/reel_sunset_en.mp4 (85db772581455ef242b9c0baa3786f9458a80922) | https://raw.githubusercontent.com/dmikonov/volunteer/85db772581455ef242b9c0baa3786f9458a80922/out/ci/sunset_en/prev.mp4 | без строки | прогноз: Coach tip «best ~06:00» крупно | ЧЕРНОВИК, Диме к публикации не предлагается: слепые зрители r3 5/6/4/4, r4 4/6/4/4 (один тёмный закат 720p на все советы, картинка не показывает ни один признак). Слот был бы k=22, дневной около 14:15 |
Мастер: raw-ссылка reel_thunder_he.mp4 / reel_sunset_en.mp4 того же коммита. Подписи: docs/captions-10nov.md. Музыка mixkit-83 (12.11 = mixkit-48).
Клипы (не повторять неделю): HE Mixkit 48854, 9624, 17969, Pexels 8713107; ИИ th_sit/th_look/th_paddle/th_shelter/th_car (Z-Image 111006/111010/111008/111002/111004 + Wan 2.2). EN Mixkit 6892, 38901, 1128, Pexels 8713110, 8713111.
Запас после этой ночи: 10.11 HE+EN ждут ок, 11.11 HE+EN ждут ок, 12.11 HE+EN ждут ок, 13.11 HE ждёт ок (EN черновик).

## 11.11 ночью: 14.11 HE «почему инструкторы берут новичков на скучный пляж» (Сп01, форма «почему»), только настоящие кадры
Сегодня Ср 11.11: HE sets_he и EN sets_en ждут ок Димы, ничего не опубликовано (ок нет с 23.10). EN sets_en при ок уйдёт в дневной слот около 14:15 (k=20). Тизер sets_he обещает «ייבוש חליפה» (тема снята 09.11): перед выходом менять на тему 12.11.
EN 14.11 (Т205 трим) не собран: в бесплатном стоке нет кадра проблемы (новичок едет прямо к берегу в пене), правило 58 и пункт 44; есть только езда опытных по стенке (Pexels 4961454, 13169680, st_rip3).
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Сб 14.11 | HE | שמתם לב שמדריכים תמיד לוקחים מתחילים לחוף הכי משעמם? (2 вещи с берега: тёмные пятна = камни, полоса без волн у мола = течение; на песке падаешь и встаёшь) | out/ci/spot_he/reel_spot_he.mp4 (0f9ddaba85c194a3848eda9e51a1fe2390dc29d7), 35.97 с | https://raw.githubusercontent.com/dmikonov/volunteer/0f9ddaba85c194a3848eda9e51a1fe2390dc29d7/out/ci/spot_he/prev.mp4 | со строкой | мягкая подводка: «שאלו את המאמן באפליקציה» голосом, заголовком и субтитром (полоса с кнопкой убрана после слепого зрителя) | собран 11.11 ночью (r8). Слепые зрители r3 6/6/5/5, r4 7/7/6/6 (сохранил бы: да), r6 7/7/6/6 (сохранил бы: да, лайк/переслал «может быть»). До 8 не дотянул: кадр течения не израильский и без мола, «тёмные пятна» показаны дроном, а не с берега, хвост после итога 8 с. Факты ⚑ ждут Диму. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/0f9ddaba85c194a3848eda9e51a1fe2390dc29d7/out/ci/spot_he/reel_spot_he.mp4 . Подписи: docs/captions-11nov.md. Музыка mixkit-48 (13.11 = mixkit-83).
Клипы (не повторять неделю): Pexels 9823083 (Тель-Авив, урок на софтах), 4093785 (вид из Яффо), 18224893, 20256023; Mixkit 9294, 6963, 51502; st_rip1 (rip3, 23.10). ИИ-кадров нет.
Запас после этой ночи: 11.11 HE+EN ждут ок, 12.11 HE+EN ждут ок, 13.11 HE ждёт ок (EN черновик), 14.11 HE ждёт ок (EN нет).

## 12.11 ночью: 15.11 «течение как выход в лайнап» (Т301) HE и EN, только настоящие кадры
Сегодня Чт 12.11: HE lastwave_he и EN lastwave_en ждут ок Димы, ничего не опубликовано (ок нет с 23.10). EN lastwave_en при ок уйдёт в ночной слот около 22:15 (k=21). Тизеры lastwave обещают «из пены на зелёную волну» (не собрано): перед выходом менять (HE на грозу, EN на закат), см. запись 10.11.
Тизер 15.11 HE обещает «מתלבשים ברוח בלי לקפוא» (тема плана 18.11), потому что тема 16.11 (спот для новичка) уже собрана 11.11 на 14.11. EN тизер обещает тему 17.11 «big boards aren't just for beginners» (EN 16.11 «локалы» вышла 07.11).
| Дата | Аккаунт | Тема | Файлы | Превью | T1 | Интеграция | Статус |
|---|---|---|---|---|---|---|---|
| Вс 15.11 | HE | למה גולשים ותיקים חותרים החוצה בדיוק איפה שאין גלים? (פס בלי שבירה = זרם, חותרים בתוכו וזזים הצידה לגל, מתחילים לא נכנסים, נתפסתם: במקביל לחוף) | out/ci/rchan_he/reel_rchan_he.mp4 (dc6ed652765437aafe68de783d43156b34f64de1), 35.96 с | https://raw.githubusercontent.com/dmikonov/volunteer/dc6ed652765437aafe68de783d43156b34f64de1/out/ci/rchan_he/prev.mp4 | без строки | прогноз: плитка «גובה גל» крупно поверх моря (запись прогноза HE, 0.9 м) | собран 12.11 ночью (r5). Слепые зрители r2 6/5/4/6, r3 7/5/4/5 (лайк/сохранить «может быть»). До 8 не дотянул: нет кадра, где сёрфер гребёт по каналу рядом с пеной, сток из разных мест (Бали, риф, пляж с течением), плитка 0.9 м без порога. Факты ⚑ ждут Диму. Ждёт ок Димы |
| Вс 15.11 | EN | Nobody tells you why good surfers paddle out where no waves break | out/ci/rchan_en/reel_rchan_en.mp4 (dc6ed652765437aafe68de783d43156b34f64de1), 37.64 с | https://raw.githubusercontent.com/dmikonov/volunteer/dc6ed652765437aafe68de783d43156b34f64de1/out/ci/rchan_en/prev.mp4 | со строкой | прогноз: плитка «Wave height 1.4 m» крупно поверх моря | собран 12.11 ночью (r5). Слепые зрители r2 6/4/4/6, r3 6/5/5/6. Голос Andrew -6%, 2.84 слова/с. До 8 не дотянул: то же. Слот по тесту: k=24, дневной около 14:15. Ждёт ок Димы |
Мастер для публикации: https://raw.githubusercontent.com/dmikonov/volunteer/dc6ed652765437aafe68de783d43156b34f64de1/out/ci/rchan_{he,en}/reel_rchan_{he,en}.mp4 . Подписи: docs/captions-12nov.md. Музыка mixkit-83 (14.11 = mixkit-48).
Клипы (не повторять неделю): Pexels 15317073, 6989125, 31845098 (= 32889391), 7498300, 10540776; Mixkit 36924, 1075; st_rip2 (HE и EN), st_rip1 (только EN; в HE он был 14.11). ИИ-кадров нет.
Запас после этой ночи: 12.11 HE+EN ждут ок, 13.11 HE ждёт ок (EN черновик), 14.11 HE ждёт ок (EN нет), 15.11 HE+EN ждут ок.

## 15.11 ночью: инцидент с веткой, D+3 (18.11) не собран
Сегодня Вс 15.11: HE и EN rchan ждут ок Димы, ничего не опубликовано. EN при ок уйдёт в дневной слот около 14:15 (k=24).
Инцидент: коммит cefe91c (вечерняя задача сторис «הים היום», 14.11 18:43 UTC) удалил из ветки всё, кроме forecast_posts/today-2026-11-15 (7176 файлов → 2). Восстановлено коммитом f42c90e (дерево 11da257 + две новые картинки сторис). Временная ветка tmp-restore-base (= 11da257) осталась: удаление через прокси не прошло, её можно удалить.
18.11 не собран. HE по плану «переодеться на ветру» (С22, тизер 15.11 его обещает): в бесплатном стоке нет кадра проблемы (человек мёрзнет и переодевается на ветру), есть только «застёгивает гидрик» (Coverr), это не проблема (правило 58, пункт 44). EN по плану Т202 «взлёт под углом»: тот же недостаток стока, что 11.11 (нет новичка, который едет прямо в пене). Главное: очередь 12-15.11 (8 рилсов) стоит без ок 23 дня, Диме задан вопрос, продолжать ли ночные сборки в прежнем виде.
Запас после этой ночи: 15.11 HE+EN ждут ок; 12-14.11 устарели по дате.

## 17.11 ночью: сборки нет, ждём решения Димы
Сегодня Вт 17.11: в очереди на 17.11 рилсов нет (не собран), публиковать нечего. 15.11 rchan HE+EN устарели по дате (по плану 21.11-20.12 rchan_he стоит на 09.12, «есть сборка»).
D+3 (Пт 20.11, «итог месяца», Х01) не собран: ответа Димы на вопрос 15.11 (продолжать ли ночные сборки в прежнем виде, ок не было 25 дней) нет. Ночная сборка 16.11 ничего не закоммитила.
Готовые сборки под план 21.11-20.12 (нужен только новый тизер «מחר»): storm_he 22.11, sets_he 24.11, dropin_he 27.11, ears_he 29.11, drop_he 01.12, tar_he 04.12, rchan_he 09.12, thunder_he 10.12, keys_he 11.12 и др. (см. content-plan-21nov-20dec.md, пометка «есть сборка»).
Запас после этой ночи: пусто по датам 17-20.11.

## 18.11 ночью: сборки нет, ждём решения Димы
Сегодня Ср 18.11: в очереди на 18.11 рилсов нет, публиковать нечего (HE и EN). D+3 (Сб 21.11: HE Л03 «переодеться на ветру», EN по плану 21.11) не собран: ответа Димы на вопрос 15.11 нет (ок не было 26 дней).
Готовые сборки под план 21.11-20.12 по-прежнему ждут ок (нужен только новый тизер «מחר»): storm_he 22.11, sets_he 24.11, dropin_he 27.11 и др.
Запас после этой ночи: пусто по датам 18-21.11.

## 19.11 ночью: сборки нет, ждём решения Димы
Сегодня Чт 19.11: в очереди на 19.11 рилсов нет, публиковать нечего (HE и EN). D+3 (Вс 22.11: HE Б05 «первый зимний шторм», есть сборка storm_he, нужен новый тизер «מחר»; EN Е08 «холодная голова при нырке») не собран: ответа Димы на вопрос 15.11 нет (ок не было 27 дней). При ок EN 22.11 ушёл бы по тесту k=31, ночной около 22:15.
Готовые сборки под план 21.11-20.12 по-прежнему ждут ок: storm_he 22.11, sets_he 24.11, dropin_he 27.11, ears_he 29.11, drop_he 01.12 и др.
Запас после этой ночи: пусто по датам 19-22.11.

## 20.11 ночью: сборки нет, ждём решения Димы
Сегодня Пт 20.11: в очереди на 20.11 рилсов нет, публиковать нечего (HE и EN). D+3 (Пн 23.11: HE и EN Т105 «нос уходит под воду на взлёте») не собран: ответа Димы на вопрос 15.11 нет (ок не было 28 дней). При ок EN 23.11 ушёл бы по тесту k=32, дневной около 14:15.
Статистика: новых опубликованных рилсов с 22.10 нет, журнал и уроки не менялись. Выводы T1 и теста слотов невозможны (опубликовано меньше 6 на аккаунт по схеме).
Готовые сборки под план 21.11-20.12 по-прежнему ждут ок: storm_he 22.11, sets_he 24.11, dropin_he 27.11, ears_he 29.11, drop_he 01.12 и др.
Запас после этой ночи: пусто по датам 20-23.11.

## 21.11 ночью: сборки нет, ждём решения Димы
Сегодня Сб 21.11: в очереди на 21.11 рилсов нет, публиковать нечего (HE и EN). D+3 (Вт 24.11) не собран: ответа Димы на вопрос 15.11 нет (ок не было 29 дней). По плану 24.11 у HE есть сборка sets_he (нужен только новый тизер «מחר»). При ок EN 24.11 ушёл бы по тесту k=33, ночной около 22:15.
Статистика: см. срез 21.11 в reel-learnings.md (ночная сборка не выходила, HE-рилсы Димы выходят каждый вечер около 20:30).
Запас после этой ночи: пусто по датам 21-24.11.

## 22.11 ночью: сборки нет, ждём решения Димы
Сегодня Вс 22.11: в очереди на 22.11 рилсов с ок нет, публиковать нечего (HE и EN). По плану 22.11 у HE есть сборка storm_he (Б05, нужен новый тизер «מחר»), ок нет. При ок EN 22.11 ушёл бы по тесту k=31, ночной около 22:15.
D+3 (Ср 25.11: HE Б24 «супер Эль-Ниньо», EN по плану 25.11) не собран: ответа Димы на вопрос 15.11 нет (ок не было 30 дней).
Статистика: см. срез 22.11 в reel-learnings.md.
Запас после этой ночи: пусто по датам 22-25.11.

## 23.11 ночью: сборки нет, ждём решения Димы
Сегодня Пн 23.11: в очереди на 23.11 рилсов с ок нет, публиковать нечего (HE и EN). При ок EN 23.11 ушёл бы по тесту k=32, дневной около 14:15.
D+3 (Чт 26.11: HE С04 «аренда или своя доска», EN С03 «первая доска: объём», обе темы снаряжения, факты ⚑ ждут Диму) не собран: ответа Димы на вопрос 15.11 нет (ок не было 31 день).
Статистика: см. срез 23.11 в reel-learnings.md.
Запас после этой ночи: пусто по датам 23-26.11.

## 24.11 ночью: сборки нет, ждём решения Димы
Сегодня Вт 24.11: в очереди на 24.11 рилсов с ок нет, публиковать нечего (HE и EN). По плану 24.11 есть сборки sets_he и sets_en (М05, нужен новый тизер «מחר» / «Tomorrow»), ок нет. При ок EN 24.11 ушёл бы по тесту k=33, ночной около 22:15.
D+3 (Пт 27.11: HE и EN Э01 «дроп-ин», есть сборки dropin_he и dropin_en, нужен новый тизер) не пересобран: ответа Димы на вопрос 15.11 нет (ок не было 32 дня).
Статистика: см. срез 24.11 в reel-learnings.md.
Запас после этой ночи: пусто по датам 24-27.11.

## 25.11 ночью: сборки нет, ждём решения Димы
Сегодня Ср 25.11: в очереди на 25.11 рилсов с ок нет, публиковать нечего (HE и EN). При ок EN 25.11 ушёл бы по тесту k=34, дневной около 14:15.
D+3 (Сб 28.11: HE С02 «гидрик зимой», нужна таблица Димы ⚑; EN С21 «капюшон и шапка» ⚑) не собран: ответа Димы на вопрос 15.11 нет (ок не было 33 дня).
24.11 вне ночной сборки вышли рилсы HE DgIQu4hguJQ и EN DgIQo-RlN08 (17:19), см. срез 25.11 в reel-learnings.md.
Запас после этой ночи: пусто по датам 25-28.11.

## 26.11 ночью: сборки нет, ждём решения Димы
Сегодня Чт 26.11: в очереди на 26.11 рилсов с ок нет, публиковать нечего (HE и EN). При ок EN 26.11 ушёл бы по тесту k=35, ночной около 22:15.
D+3 (Вс 29.11) не собран: ответа Димы на вопрос 15.11 нет (ок не было 34 дня). По плану 29.11 у HE есть сборка ears_he (нужен новый тизер «מחר»).
Статистика: см. срез 26.11 в reel-learnings.md (EN DgIQo-RlN08 за 31 ч: 2060 просм., пролист. 33.8%, лучший EN-старт месяца).
Запас после этой ночи: пусто по датам 26-29.11.

## 27.11 ночью: сборки нет, ждём решения Димы
Сегодня Пт 27.11: в очереди на 27.11 рилсов с ок нет, публиковать нечего (HE и EN). По плану 27.11 есть сборки dropin_he и dropin_en (Э01, нужен новый тизер «מחר» / «Tomorrow»), ок нет. При ок EN 27.11 ушёл бы по тесту k=36, дневной около 14:15.
D+3 (Пн 30.11: HE М03 «утро или день: почему утром волна чище» ⚑, EN М02 «офшор и оншор») не собран: ответа Димы на вопрос 15.11 нет (ок не было 35 дней).
Статистика: см. срез 27.11 в reel-learnings.md (EN DgIQo-RlN08 через 55 ч: 2070 просм., пролист. 33.9%, записан урок про хук «Why does your X die...»).
Запас после этой ночи: пусто по датам 27-30.11.

## 28.11 ночью: сборки нет, ждём решения Димы
Сегодня Сб 28.11: в очереди на 28.11 рилсов с ок нет, публиковать нечего (HE и EN; HE С02 «гидрик зимой» и EN С21 «капюшон» ждут факты ⚑). При ок EN 28.11 ушёл бы по тесту k=37, ночной около 22:15.
D+3 (Вт 01.12: HE и EN Б04 «не бросай доску», есть сборки drop_he и drop_en, нужен только новый тизер «מחר» / «Tomorrow») не пересобран: ответа Димы на вопрос 15.11 нет (ок не было 36 дней). При ок EN 01.12 ушёл бы по тесту k=40, дневной около 14:15.
Статистика: см. срез 28.11 в reel-learnings.md (второй ролик ретрита DgQATXjhkC4 за 7 ч: 3167 просм., пролист. 41.7%, пересылки 16).
Запас после этой ночи: пусто по датам 28.11-01.12.

## 29.11 ночью: сборки нет, ждём решения Димы
Сегодня Вс 29.11: в очереди на 29.11 рилсов с ок нет, публиковать нечего (HE и EN). По плану 29.11 у HE есть сборка ears_he (Ф02, факты ⚑, нужен новый тизер «מחר»), ок нет; EN Т204 «тёртл-ролл на лонгборде» не собран. При ок EN 29.11 ушёл бы по тесту k=38, дневной около 14:15.
D+3 (Ср 02.12: HE и EN Т106 «где лежать на доске») не собран: ответа Димы на вопрос 15.11 нет (ок не было 37 дней); для техники «так / не так» в бесплатном стоке нет одного человека с одного ракурса (урок 30.10). При ок EN 02.12 ушёл бы по тесту k=41, ночной около 22:15.
Статистика: см. срез 29.11 в reel-learnings.md (ролик ретрита DgQATXjhkC4 за 31 ч: 4318 просм., охват 2811, пересылки 18).
Запас после этой ночи: пусто по датам 29.11-02.12.

## 30.11 ночью: сборки нет, ждём решения Димы
Сегодня Пн 30.11: в очереди на 30.11 рилсов с ок нет, публиковать нечего (HE М03 «утро или день» ⚑ и EN М02 «офшор и оншор» не собраны). При ок EN 30.11 ушёл бы по тесту k=39, ночной около 22:15.
D+3 (Чт 03.12: HE и EN Ин02 «10 учеников за 10 минут», рубрика «Инструкторы», единственный в месяце рилс, где продукт и есть тема) не собран: ответа Димы на вопрос 15.11 нет (ок не было 38 дней). При ок EN 03.12 ушёл бы по тесту k=42, дневной около 14:15.
Статистика: см. срез 30.11 в reel-learnings.md (ролик ретрита DgQATXjhkC4 через 55 ч: 4408 просм., охват 2855, пересылки 18, сохр. 1).
Ветка: коммит прогноза недели 1c8a9e2 (29.11) удалил docs, tools, reels и остальное; восстановлено коммитом d7de733.
Запас после этой ночи: пусто по датам 30.11-03.12.

## 01.12 ночью: сборки нет, ждём решения Димы
Сегодня Вт 01.12: в очереди на 01.12 рилсов с ок нет, публиковать нечего. По плану 01.12 есть сборки drop_he и drop_en (Б04 «не бросай доску», нужен только новый тизер «מחר» / «Tomorrow»), ок нет. При ок EN 01.12 ушёл бы по тесту k=40, дневной около 14:15.
D+3 (Пт 04.12: HE Л01 «смола на ногах» ⚑, есть сборка tar_he, нужен новый тизер; EN Т110 «грудь вверх при гребле», не собран) не собран: ответа Димы на вопрос 15.11 нет (ок не было 39 дней).
Статистика: см. срез 01.12 в reel-learnings.md (ролик ретрита DgQATXjhkC4 через 79 ч: 4464 просм., охват 2896, пересылки 18; раздача закончилась).
Запас после этой ночи: пусто по датам 01-04.12.

## 02.12 ночью: сборки нет, ждём решения Димы
Сегодня Ср 02.12: в очереди на 02.12 рилсов с ок нет, публиковать нечего (HE и EN Т106 «где лежать на доске» не собраны: в бесплатном стоке нет одного человека с одного ракурса для «так / не так»). При ок EN 02.12 ушёл бы по тесту k=41, ночной около 22:15.
D+3 (Сб 05.12: HE С16 «ботинки и перчатки» ⚑, EN Е09 «5/4 или 4/3» ⚑) не собран: темы снаряжения ждут факты Димы, ответа на вопрос 15.11 нет (ок не было 40 дней).
Статистика: см. срез 02.12 в reel-learnings.md (новый HE-рилс вне сборки DgagpkwBB-d 01.12, за 5.5 ч 1777 просм.).
Запас после этой ночи: пусто по датам 02-05.12.

## 03.12 ночью: сборки нет, ждём решения Димы
Сегодня Чт 03.12: в очереди на 03.12 рилсов с ок нет, публиковать нечего (HE и EN Ин02 «10 учеников за 10 минут» не собраны). При ок EN 03.12 ушёл бы по тесту k=42, дневной около 14:15.
D+3 (Вс 06.12: HE Г06 «плохая сессия: как не бросить», EN Т212 «одна вещь за раз») не собран: ответа Димы на вопрос 15.11 нет (ок не было 41 день).
Статистика: см. срез 03.12 в reel-learnings.md (Дима сам выложил EN-рилс «pocket» DgdalYQsjMR 02.12 22:30, пара к HE DgagpkwBB-d).
Запас после этой ночи: пусто по датам 03-06.12.

## 04.12 ночью: сборки нет, ждём решения Димы
Сегодня Пт 04.12: в очереди на 04.12 рилсов с ок нет, публиковать нечего. По плану 04.12 у HE есть сборка tar_he (Л01 «смола на ногах» ⚑, нужен новый тизер «מחר»), ок нет; EN Т110 «грудь вверх при гребле» не собран. При ок EN 04.12 ушёл бы по тесту k=43, ночной около 22:15.
D+3 (Пн 07.12: HE и EN Э02 «где сидеть в лайнапе») не собран: ответа Димы на вопрос 15.11 нет (ок не было 42 дня). При ок EN 07.12 ушёл бы по тесту k=46, дневной около 14:15.
Статистика: см. срез 04.12 в reel-learnings.md (третий ролик ретрита DgfsHzHBHqo за 5.5 ч: пролист. 74%).
Запас после этой ночи: пусто по датам 04-07.12.

## 05.12 ночью: сборки нет, ждём решения Димы
Сегодня Сб 05.12: в очереди на 05.12 рилсов с ок нет, публиковать нечего (HE С16 «ботинки и перчатки» ⚑ и EN Е09 «5/4 или 4/3» ⚑ не собраны, факты ждут Диму). При ок EN 05.12 ушёл бы по тесту k=44, дневной около 14:15.
D+3 (Вт 08.12: HE М17 «мутная вода после дождя», EN Е02 «таблица приливов за 10 секунд») не собран: ответа Димы на вопрос 15.11 нет (ок не было 43 дня). При ок EN 08.12 ушёл бы по тесту k=47, ночной около 22:15.
Статистика: см. срез 05.12 в reel-learnings.md (пара «pocket»: пролистывание EN и HE одинаковое, 50% и 52%, а охват EN в 10 раз меньше).
Запас после этой ночи: пусто по датам 05-08.12.

## 06.12 ночью: сборки нет, ждём решения Димы
Сегодня Вс 06.12: в очереди на 06.12 рилсов с ок нет, публиковать нечего (HE Г06 «плохая сессия: как не бросить» и EN Т212 «одна вещь за раз» не собраны). При ок EN 06.12 ушёл бы по тесту k=45, ночной около 22:15.
D+3 (Ср 09.12: HE Т301 «течение как выход в лайнап», есть сборка rchan_he ⚑, нужен новый тизер «מחר»; EN тоже Т301, есть сборка rchan_en ⚑) не пересобран: ответа Димы на вопрос 15.11 нет (ок не было 44 дня). При ок EN 09.12 ушёл бы по тесту k=48, дневной около 14:15.
Статистика: см. срез 06.12 в reel-learnings.md (третий ролик ретрита через 53 ч: охват 418 против 2946 у второго, пролист. 68%).
Запас после этой ночи: пусто по датам 06-09.12.

## 07.12 ночью: сборки нет, ждём решения Димы
Сегодня Пн 07.12: в очереди на 07.12 рилсов с ок нет, публиковать нечего (HE и EN Э02 «где сидеть в лайнапе» не собраны). При ок EN 07.12 ушёл бы по тесту k=46, дневной около 14:15.
D+3 (Чт 10.12: HE Б21 «гроза: выходить сразу» ⚑, есть сборка thunder_he, нужен новый тизер «מחר»; EN И09 «Pipe Masters» ⚑, не собран) не пересобран: ответа Димы на вопрос 15.11 нет (ок не было 45 дней). При ок EN 10.12 ушёл бы по тесту k=49, ночной около 22:15.
Статистика: см. срез 07.12 в reel-learnings.md (новый HE-рилс вне сборки DgnA5qcztcZ «הטעות בתחתית הגל» за 9 ч: 3900 просм., пролист. 38.8%, лучший за месяц; HE +10 подписчиков).
Запас после этой ночи: пусто по датам 07-10.12.

## 09.12 ночью: сборки нет, ждём решения Димы
Сегодня Ср 09.12: в очереди на 09.12 рилсов с ок нет, публиковать нечего (HE и EN Т301 «течение как выход в лайнап», сборки rchan_he/rchan_en ⚑, нужен новый тизер, ок нет). При ок EN 09.12 ушёл бы по тесту k=48, дневной около 14:15.
D+3 (Сб 12.12: HE Сп01 «спот для новичка зимой», есть сборка spot_he ⚑, нужен новый тизер «מחר»; EN Е05 «Португалия зимой» ⚑, не собран) не пересобран: ответа Димы на вопрос 15.11 нет (ок не было 47 дней). При ок EN 12.12 ушёл бы по тесту k=51, ночной около 22:15.
Статистика: см. срез 09.12 в reel-learnings.md (HE DgnA5qcztcZ «הטעות בתחתית הגל» через 57 ч: 5200 просм., пролист. 37.7%, сохр. 11; хук «ошибка почти всех здесь» подтверждён).
Запас после этой ночи: пусто по датам 09-12.12.

## 10.12 ночью: сборки нет, ждём решения Димы
Сегодня Чт 10.12: в очереди на 10.12 рилсов с ок нет, публиковать нечего (HE Б21 «гроза: выходить сразу», есть сборка thunder_he ⚑, нужен новый тизер «מחר»; EN И09 «Pipe Masters» ⚑ не собран). При ок EN 10.12 ушёл бы по тесту k=49, ночной около 22:15.
D+3 (Вс 13.12: HE Ф14 «вода в носу: как не наглотаться», EN Т113 «ехать вдоль, а не к берегу») не собран: ответа Димы на вопрос 15.11 нет (ок не было 48 дней). При ок EN 13.12 ушёл бы по тесту k=52, дневной около 14:15.
Статистика: см. срез 10.12 в reel-learnings.md (новых рилсов нет; HE DgnA5qcztcZ через 81 ч: 5386 просм., охват 3618, сохр. 11; подписчики без изменений).
Запас после этой ночи: пусто по датам 10-13.12.

## 11.12 ночью: сборки нет, ждём решения Димы
Сегодня Пт 11.12: в очереди на 11.12 рилсов с ок нет, публиковать нечего (HE Л02 «ключи и телефон», есть сборка keys_he, нужен новый тизер «מחר»; EN Т205 «трим: ехать по стенке» не собран). При ок EN 11.12 ушёл бы по тесту k=50, дневной около 14:15.
D+3 (Пн 14.12: HE и EN Б15 «холод: признаки, что пора выходить» ⚑) не собран: ответа Димы на вопрос 15.11 нет (ок не было 49 дней). При ок EN 14.12 ушёл бы по тесту k=53, ночной около 22:15.
Статистика: см. срез 11.12 в reel-learnings.md (новый HE-рилс вне сборки DgxObVXsO9l «יום אחרי הסערה» за 10 ч: 1648 просм., пролист. 57.6%).
Запас после этой ночи: пусто по датам 11-14.12.

## 12.12 ночью: сборки нет, ждём решения Димы
Сегодня Сб 12.12: в очереди на 12.12 рилсов с ок нет, публиковать нечего (HE Сп01 «спот для новичка зимой», есть сборка spot_he ⚑, нужен новый тизер «מחר»; EN Е05 «Португалия зимой» ⚑ не собран). При ок EN 12.12 ушёл бы по тесту k=51, ночной около 22:15.
D+3 (Вт 15.12: HE и EN Ф01 «разминка 5 минут», есть сборки warmup_he и warmup2_en, нужен только новый тизер «מחר» / «Tomorrow») не пересобран: ответа Димы на вопрос 15.11 нет (ок не было 50 дней). При ок EN 15.12 ушёл бы по тесту k=54, дневной около 14:15.
Статистика: см. срез 12.12 в reel-learnings.md (HE DgxObVXsO9l «יום אחרי הסערה» за 34 ч: 2245 просм., пролист. 56.6%, пересылки 14, сохр. 1; HE +3 подписчика).
Запас после этой ночи: пусто по датам 12-15.12.

## 13.12 ночью: сборки нет, ждём решения Димы
Сегодня Вс 13.12: в очереди на 13.12 рилсов с ок нет, публиковать нечего (HE Ф14 «вода в носу: как не наглотаться» и EN Т113 «ехать вдоль, а не к берегу» не собраны). При ок EN 13.12 ушёл бы по тесту k=52, дневной около 14:15.
D+3 (Ср 16.12: HE С25 «3/2 или 4/3 утром зимой» ⚑, факты снаряжения ждут Диму; EN Т203 «дак-дайв») не собран: ответа Димы на вопрос 15.11 нет (ок не было 51 день). При ок EN 16.12 ушёл бы по тесту k=55, ночной около 22:15.
Статистика: см. срез 13.12 в reel-learnings.md (HE DgxObVXsO9l «יום אחרי הסערה» через 58 ч: 2325 просм., пролист. 56.5%, сохр. 1, пересылки 15; против хука-ошибки DgnA5qcztcZ в 2.2 раза меньше просмотров, записан урок).
Запас после этой ночи: пусто по датам 13-16.12.

## 14.12 ночью: сборки нет, ждём решения Димы
Сегодня Пн 14.12: в очереди на 14.12 рилсов с ок нет, публиковать нечего (HE и EN Б15 «холод: признаки, что пора выходить» ⚑ не собраны). При ок EN 14.12 ушёл бы по тесту k=53, ночной около 22:15.
D+3 (Чт 17.12: HE и EN М23 «период 12 секунд: что значит цифра») не собран: ответа Димы на вопрос 15.11 нет (ок не было 52 дня). При ок EN 17.12 ушёл бы по тесту k=56, дневной около 14:15.
Статистика: см. срез 14.12 в reel-learnings.md (новых рилсов нет; HE DgxObVXsO9l через 82 ч: 2384 просм., пролист. 56.3%, раздача встала).
Запас после этой ночи: пусто по датам 14-17.12.

## 16.12 ночью: D+3 не собран, вместо него версия «сетов» без привязки к дате
Сегодня Ср 16.12: рилсов с ок нет, публиковать нечего (HE С25 ⚑ и EN Т203 не собраны). При ок EN 16.12 ушёл бы по тесту k=55, ночной около 22:15.
D+3 (Сб 19.12: HE и EN Г01 «страх больших волн») не собран: 11 HE и 5 EN сборок ждут ок 54 дня, ответа на вопрос 15.11 нет. k=58, дневной около 14:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| без даты | HE | איזה גל בסט הזה שלכם? (М05) | out/ci/sets_he_notease/reel_sets_he_notease.mp4 и prev.mp4 (коммит этой ночи), 23.5 с | без строки | sets_he (471b8e9) с обрезанным концом «מחר: חליפה», звук плавно затухает, -14.6 LUFS. Анонса «завтра» нет (отступление от раздела I). Слепой зритель исходной версии 6/7/6/7, новый не запускался. Последний кадр: сёрфер падает, результата нет. Подпись: docs/captions-08nov.md (HE). Ждёт ок Димы |
sets_en не предлагать: текст вылезает за плашку, нужна пересборка.
Запас: по датам 16-19.12 пусто.

## 17.12 ночью: D+3 не собран, вместо него исправлен EN «сеты», пара к HE от 16.12
Сегодня Чт 17.12: рилсов с ок нет, публиковать нечего (HE и EN М23 «период 12 секунд» не собраны). При ок EN 17.12 ушёл бы по тесту k=56, дневной около 14:15.
D+3 (Вс 20.12: HE и EN Х01 «итог месяца») не собран: 11 HE и 5 EN сборок ждут ок 55 дней, ответа на вопрос 15.11 нет. k=59, ночной около 22:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| без даты | EN | Which wave in this set is yours? (М05) | out/ci/sets_en_notease/reel_sets_en_notease.mp4 и prev.mp4 (коммит этой ночи), 25.88 с | без строки | Исправлен sets_en (471b8e9): список влезает в плашку, заголовок не заходит на плитку PERIOD, убраны номера на одной волне, кадры светлее, в финале сёрфер едет, а не падает. Анонса «завтра» нет (отступление от раздела I). -14.6 LUFS. Слепой зритель первой правки 5/7/4/6 (лайк и сохранить «может быть», переслать нет), после последних правок заново не запускался. До 8 не дотянул: нет кадра, где видно несколько волн сета, совет 2 показан на спокойной воде, люди в кадрах разные. Подпись: docs/captions-17dec.md. Ждёт ок Димы |
Оверлеи: tools/reel/local/sets_en_notease_ov.py. Старый sets_en не публиковать.
Запас: по датам 17-20.12 пусто; без даты HE и EN «сеты».

## 18.12 ночью: D+3 не собран (нет голоса F5 и фактов), исправлен HE «сеты»
Сегодня Пт 18.12: рилсов с ок нет, публиковать нечего (HE и EN Т103 «грести раньше» не собраны). При ок EN 18.12 ушёл бы по тесту k=57, ночной около 22:15.
D+3 (Пн 21.12) не собран. HE Л16 «что ждёт в машине зимой»: коннектор Hugging_face не авторизован, нет f5_hebrew_say, озвучить новый текст голосом 3 нечем. EN С21 «капюшон и шапка» ⚑: факты о снаряжении Дима подтверждает до сборки (пункт 52). k=60, дневной около 14:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| без даты | HE | איזה גל בסט הזה שלכם? (М05), v2 | out/ci/sets_he_v2/reel_sets_he_v2.mp4 и prev.mp4 (коммит этой ночи), 23.52 с | без строки | Заменяет sets_he_notease (16.12). Звук тот же, -14.6 LUFS. Исправлено: в финале сёрфер едет, а не падает; убраны номера 1-2-3 с одной волны; плитка приложения без обрезанного свечения; кадры светлее. Анонса «завтра» нет (отступление от раздела I). Слепой зритель 7/7/6/6 (лайк и сохранить «может быть», переслать нет), до 8 не дотянул: нет кадра, где видно весь сет; люди в кадрах разные; карточка приложения 3.6 с; финальный список на экране 2.1 с. Подпись: docs/captions-08nov.md (HE). Ждёт ок Димы |
sets_he_notease больше не предлагать. Сборка: tools/reel/local/sets_he_v2.sh.
Запас: по датам 18-21.12 пусто; без даты HE sets_he_v2 и EN sets_en_notease.

## 19.12 ночью: D+3 HE собран без нового голоса (storm_he_v2), EN не собран
Сегодня Сб 19.12: рилсов с ок нет, публиковать нечего (HE и EN Г01 «страх больших волн» не собраны). При ок EN 19.12 ушёл бы по тесту k=58, дневной около 14:15.
D+3 (Вт 22.12): HE Б05 «первый зимний шторм» собран из storm_he (04.11). EN Е19 «дождь и стоки» ⚑ не собран: факты Дима подтверждает до сборки (пункт 52). При ок EN 22.12 ушёл бы по тесту k=61, ночной около 22:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| Вт 22.12 | HE | סערה בים? כולם חושבים שזה גלים טובים (Б05) | out/ci/storm_he_v2/reel_storm_he_v2.mp4 и prev.mp4 (коммит этой ночи), 33.04 с | со строкой (как в storm_he) | Голос и кадры 0-30.6 с те же, что в storm_he. Старый анонс «מחר, למה החרטום נכנס למים» (голос и надпись) убран; новый анонс по плану 23.12 только надписью «מחר: איפה לשכב על הגלשן» поверх гребущего сёрфера, 2.4 с, под музыку (Hugging_face не авторизован, голоса F5 нет). Музыка та же (mixkit-83 с 22.5 с), -14.5 LUFS. Слепой зритель 7/8/8/6 (лайк да, сохранить и переслать «может быть»), после него «מחר:» увеличен и тихий хвост сокращён с 3.4 до 2.4 с. Не исправлено: маяк дважды (3-7 и 17-21 с), «ждём два дня» 4 с без нового кадра (точка ухода 18-20 с), голубая надпись на белой пене 12-14 с, сток из разных побережий. Факты ⚑: «ждать два дня после шторма», «48 часов после дождя» в подписи. Подпись: docs/captions-04nov.md (HE storm_he), без изменений. Ждёт ок Димы |
Сборка: тизер-карточка Rubik 800 (как ov_png .t2), склейка кадров 0-765 из storm_he + Mixkit 1076 с 7.8 с; музыка скачана на CI (tools/reel/ci/d19_music.sh), сведение как в ov_ff.py.
Запас: 22.12 HE storm_he_v2 (ждёт ок); без даты HE sets_he_v2 и EN sets_en_notease.

## 20.12 ночью: D+3 не собран (Т106 нужен свой кадр, Hugging_face без входа)
Сегодня Вс 20.12: рилсов с ок нет, публиковать нечего (HE и EN Х01 «итог месяца» не собраны). При ок EN 20.12 ушёл бы по тесту k=59, ночной около 22:15.
D+3 (Ср 23.12: HE и EN Т106 «где лежать на доске») не собран: для «так / не так» нужен один человек с одного ракурса, в бесплатном стоке такого нет (урок 30.10, topic-bank «нужна своя съёмка»); генерации и голоса F5 нет, Hugging_face требует входа Димы. При ок EN 23.12 ушёл бы по тесту k=62, дневной около 14:15.
Статистика: см. срез 20.12 в reel-learnings.md.
Запас: 22.12 HE storm_he_v2 (ждёт ок; его анонс «מחר: איפה לשכב על הגלשן» обещает Т106 на 23.12); без даты HE sets_he_v2 и EN sets_en_notease (ждут ок).

## 21.12 ночью: D+3 (Чт 24.12, М05 «сеты») собран из готовых сборок, добавлен анонс «завтра»
Сегодня Пн 21.12: рилсов с ок нет, публиковать нечего (HE Л16 и EN С21 ⚑ не собраны). При ок EN 21.12 ушёл бы по тесту k=60, дневной около 14:15.
D+3 (Чт 24.12): HE и EN М05 «считать сеты». Взяты sets_he_v2 (18.12) и sets_en_notease (17.12), в конец добавлен анонс «завтра» по плану 25.12 (раздел I): 2.4 с, крупное «מחר:» / «Tomorrow:», логотип, переход 0.3 с, музыка mixkit-83 продолжается. При ок EN 24.12 уйдёт по тесту k=63, ночной около 22:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| Чт 24.12 | HE | איזה גל בסט הזה שלכם? (М05), v3 | out/ci/sets_he_v3/reel_sets_he_v3.mp4 и prev.mp4 | без строки | sets_he_v2 + анонс «מחר: נעליים וכפפות / מתי באמת צריך אותן?» на кадре ботинок (still из reels/wetsuit3, 15.10, источник не записан, считаем ИИ). Слепой зритель 6/6/7/6 (лайк «может быть», сохранить да, переслать нет). До 8 не дотянул: нет кадра «сет, потом затишье», совет «выходим после последнего» на спокойной воде, карточка «זמן גל» не объяснена. Подпись: docs/captions-21dec.md. Ждёт ок Димы |
| Чт 24.12 | EN | Which wave in this set is yours? (М05), v3 | out/ci/sets_en_v3/reel_sets_en_v3.mp4 и prev.mp4 | без строки | sets_en_notease + анонс «Tomorrow: 5/4 or 4/3? Which wetsuit for winter» на ИИ-кадре (d06e/gen/e_hood, 480x832, мягкий). Голос временный (Andrew) и в нём осталось «Three fixes» (Дима 22.10 просил так не делать), переозвучить нечем. Слепой зритель 7/7/7/6.5 (сохранить да, переслать «может быть»). Мелкий текст итоговой плашки. Подпись: docs/captions-21dec.md. Ждёт ок Димы |
sets_he_v2 и sets_en_notease больше не предлагать: v3 их заменяют. Сборка: tools/reel/local/sets_v3_teaser.sh.
Запас: 22.12 HE storm_he_v2, 24.12 HE и EN sets v3 (все ждут ок).

## 22.12 ночью: D+3 (Пт 25.12) не собран, обе темы ⚑ снаряжения
Сегодня Вт 22.12: рилсов с ок нет, публиковать нечего. HE storm_he_v2 (Б05) ждёт ок Димы (если ок придёт сегодня утром, публикуется пробным). EN Е19 «дождь и стоки» ⚑ не собран; при ок EN 22.12 ушёл бы по тесту k=61, ночной около 22:15.
D+3 (Пт 25.12): HE С16 «ботинки и перчатки» ⚑ и EN Е09 «5/4 или 4/3» ⚑ не собраны: факты о снаряжении Дима подтверждает до сборки (пункт 52), ок не было 60 дней, ответа на вопрос 15.11 нет. При ок EN 25.12 ушёл бы по тесту k=64, дневной около 14:15. Анонсы sets v3 (24.12) обещают эти темы.
Статистика: см. срез 22.12 в reel-learnings.md.
Запас: 22.12 HE storm_he_v2, 24.12 HE и EN sets v3 (все ждут ок).

## 23.12 ночью: D+3 (Сб 26.12) не собран
Сегодня Ср 23.12: рилсов с ок нет, публиковать нечего (HE и EN Т106 «где лежать на доске» не собраны, нужна своя съёмка «так / не так»). При ок EN 23.12 ушёл бы по тесту k=62, дневной около 14:15.
D+3 (Сб 26.12): HE С04 «аренда или своя доска» и EN С03 «первая доска: бери объём» не собраны. HE: Hugging_face без входа, голоса F5 нет. EN: можно собрать на стоке и Andrew, но 5 сборок ждут ок 61 день, ответа на вопрос 15.11 и на пункт 2 «Что нужно от Димы» (content-plan-21dec-20jan) нет; без решения Димы новая сборка не делается. При ок EN 26.12 ушёл бы по тесту k=65, ночной около 22:15.
Вне ночной сборки 22.12 в HE вышел рилс DhQmF60JDXc «נופל מהגלשן עוד לפני שהספקת לעמוד?» (не из этой очереди).
Статистика: см. срез 23.12 в reel-learnings.md.
Запас: 22.12 HE storm_he_v2 (дата прошла), 24.12 HE и EN sets v3 (все ждут ок).

## 24.12 ночью: D+3 (Вс 27.12, Э01 «дроп-ин») собран из готовых сборок, новый анонс «завтра»
Сегодня Чт 24.12: HE и EN sets v3 (М05) ждут ок Димы, публиковать нечего. При ок HE выходит пробным утром, EN уйдёт по тесту k=63, ночной около 22:15.
D+3 (Вс 27.12): HE и EN Э01 «дроп-ин». Взяты dropin_he и dropin_en (29.10, 41bfdcb), старый голосовой анонс «מחר: איך מצלמים חבר בגל» / «Tomorrow: how to film your friend's wave» вырезан, в конец добавлен анонс по плану 28.12 только надписью, 2.5 с, «מחר:» / «Tomorrow:» 96 px, логотип, переход 0.3 с, музыка mixkit-48. При ок EN 27.12 уйдёт по тесту k=66, дневной около 14:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| Вс 27.12 | HE | מיתוס: הגל שייך למי שקם ראשון (Э01), v2 | out/ci/dropin_he_v2/reel_dropin_he_v2.mp4 и prev.mp4, 26.15 с, -15.0 LUFS | со строкой | Анонс «מחר: מים עכורים אחרי גשם / מה זה אומר לגולש?» на ИИ-кадре стока у трубы (d26/gen/rn_drain, 480x832, растянут). Слепой зритель 6/6/5/7, итог 6 (лайк и переслать «может быть», сохранить нет; анонс понравился). Точка ухода 6 с: дроп-ин на кадре не виден, после кругов чужой сёрфер в пене. Также: 11-15 с правило «кто ближе» не показано, экран приложения 18-20 с отодвигает просьбу. Подпись: docs/captions-27dec.md. Ждёт ок Димы |
| Вс 27.12 | EN | Myth: the wave belongs to whoever stands up first (Э01), v2 | out/ci/dropin_en_v2/reel_dropin_en_v2.mp4 и prev.mp4, 34.8 с, -14.8 LUFS | со строкой | Анонс «Tomorrow: Read a tide chart / in 10 seconds» на ИИ-кадре отлива (d26/gen/st_tide). Голос временный (Andrew). Слепой зритель 5/7/5/6, итог 5.5 (сохранить «может быть», переслать нет). Длина 34.8 с (норма 18-25), хук статичен 4 с, 15-18 с медленная гребля и скачок цвета, «That's how people get hurt» голубым по белой пене, анонс скучный. Подпись: docs/captions-27dec.md. Ждёт ок Димы |
Старые dropin_he/dropin_en (с анонсом 30.10) больше не предлагать. Сборка: tools/reel/local/dropin_v2_teaser.sh.
До 8 не дотянули оба: нужен кадр настоящего дроп-ина (двое на одной волне) и стоп-кадр «кто ближе к пику»; в бесплатном стоке из сессии сток-сайты закрыты, Hugging_face без входа.
Запас: 24.12 HE и EN sets v3, 27.12 HE и EN dropin v2 (все ждут ок).

## 25.12 ночью: D+3 (Пн 28.12) не собран
Сегодня Пт 25.12: рилсов с ок нет, публиковать нечего (HE С16 «ботинки и перчатки» ⚑ и EN Е09 «5/4 или 4/3» ⚑ не собраны, факты о снаряжении ждут Диму). При ок EN 25.12 ушёл бы по тесту k=64, дневной около 14:15.
D+3 (Пн 28.12): HE М17 «мутная вода после дождя» и EN Е02 «таблица приливов за 10 секунд» не собраны. HE: Hugging_face без входа, голоса F5 нет. EN: Pexels и Mixkit из сессии закрыты (24.12), 5 сборок ждут ок, ответа на пункт 2 «Что нужно от Димы» (content-plan-21dec-20jan) нет; без решения Димы новая сборка не делается (как 23.12). Анонсы dropin v2 (27.12) обещают эти темы на 28.12. При ок EN 28.12 ушёл бы по тесту k=67, ночной около 22:15.
Статистика: см. срез 25.12 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (все ждут ок).

## 26.12 ночью: D+3 (Вт 29.12) не собран
Сегодня Сб 26.12: рилсов с ок нет, публиковать нечего (HE С04 «аренда или своя доска» и EN С03 «первая доска: бери объём» не собраны). При ок EN 26.12 ушёл бы по тесту k=65, ночной около 22:15.
D+3 (Вт 29.12): HE Ф02 «уши зимой: беруши и капюшон» ⚑ (есть старая сборка ears_he, факт ждёт подтверждения Димы) и EN Т204 «тёртл-ролл на лонгборде» (нужна своя съёмка «так / не так», в бесплатном стоке нет) не собраны. 5 сборок ждут ок 64 дня, ответа на пункт 2 «Что нужно от Димы» (content-plan-21dec-20jan) нет; без решения Димы новая сборка не делается (как 23.12 и 25.12). При ок EN 29.12 ушёл бы по тесту k=68, дневной около 14:15.
Статистика: см. срез 26.12 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (все ждут ок).

## 27.12 ночью: D+3 (Ср 30.12) не собран, обе темы ⚑ новостей
Сегодня Вс 27.12: HE и EN dropin v2 (Э01) ждут ок Димы, публиковать нечего. При ок HE выходит пробным утром; EN уйдёт по тесту k=66, дневной около 14:15.
D+3 (Ср 30.12): HE Сб06 «Анат Лелиор: первый сезон в мировом туре» ⚑ и EN И11 «титул 2026 года решился на Пайплайне» ⚑ не собраны: итоги сезона и имя чемпионки Дима подтверждает до сборки (пункт 52, «Что нужно от Димы» п. 3, HE 10 и EN 10). 5 сборок ждут ок 65 дней, ответа на пункт 2 нет; без решения Димы новая сборка не делается (как 23, 25 и 26.12). При ок EN 30.12 ушёл бы по тесту k=69, ночной около 22:15.
Статистика: см. срез 27.12 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (все ждут ок).

## 28.12 ночью: D+3 (Чт 31.12, Б04 «не бросай доску») собран из готовых сборок, новый анонс «завтра»
Сегодня Пн 28.12: рилсов с ок нет, публиковать нечего (HE М17 «мутная вода после дождя» и EN Е02 «таблица приливов» не собраны). При ок EN 28.12 ушёл бы по тесту k=67, ночной около 22:15.
D+3 (Чт 31.12): HE и EN Б04. Взяты drop_he и drop_en (28.10, 231c475), старый голосовой анонс «מחר: של מי הגל» / «Tomorrow: whose wave is it» вырезан (склейка 27.40 / 30.98 с), в конец добавлен анонс по плану 01.01 (Т212) только надписью, 2.5 с, на кадре заката с сёрфером (out/ci/d26/gen/st_ride2, источник не записан, считаем ИИ), логотип, переход 0.3 с, музыка mixkit-83 (тот же трек, что в drop). При ок EN 31.12 уйдёт по тесту k=70, дневной около 14:15.
| Дата | Аккаунт | Тема | Файлы | T1 | Статус |
|---|---|---|---|---|---|
| Чт 31.12 | HE | מכירים את זה? הגלשן עף עליכם (Б04), v2 | out/ci/drop_he_v2/reel_drop_he_v2.mp4 и prev.mp4, 30.2 с, -15.2 LUFS | без строки | Превью https://raw.githubusercontent.com/dmikonov/volunteer/7ba6473a79a8149d3c93d2747f68e2ac95df67ec/out/ci/drop_he_v2/prev.mp4 . Анонс «מחר: מטרה אחת לשנה / למה חמש מטרות מאטות?». Слепой зритель 7/5/7/4, итог 5.5 (лайк и сохранить «может быть», переслать нет). Точки ухода: экран приложения (мелкий текст), «так» и «не так» одним кадром; хук без удара доской; анонс не связан с темой. Подпись: docs/captions-31dec.md. Ждёт ок Димы |
| Чт 31.12 | EN | Sound familiar? Your board flies at you (Б04), v2 | out/ci/drop_en_v2/reel_drop_en_v2.mp4 и prev.mp4, 33.8 с, -15.1 LUFS | без строки | Превью https://raw.githubusercontent.com/dmikonov/volunteer/7ba6473a79a8149d3c93d2747f68e2ac95df67ec/out/ci/drop_en_v2/prev.mp4 . Анонс «Tomorrow: One surf goal for 2027 / Why five slow you down». Голос временный (Andrew). Слепой зритель тот же итог 5.5. Длина 33.8 с (норма 18-25). Подпись: docs/captions-31dec.md. Ждёт ок Димы |
Старые drop_he/drop_en (с анонсом 28.10) больше не предлагать. Сборка: tools/reel/local/drop_v2_teaser.sh.
До 8 не дотянули оба: нужен кадр удара доской и сплит «так / не так» одним человеком (своя съёмка, «Что нужно от Димы» п. 5).
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (дата прошла), 31.12 HE и EN drop v2 (все ждут ок).

## 29.12 ночью: D+3 (Пт 01.01, Т212 «одна цель на год») не собран
Сегодня Вт 29.12: рилсов с ок нет, публиковать нечего (HE Ф02 «уши зимой» ⚑ и EN Т204 «тёртл-ролл на лонгборде» не собраны). При ок EN 29.12 ушёл бы по тесту k=68, дневной около 14:15.
D+3 (Пт 01.01): HE и EN Т212 «одна вещь за раз: цель на новый год» не собраны, готовой сборки нет (out/ci без т212). 6 сборок ждут ок 67 дней, ответа на пункт 2 «Что нужно от Димы» (content-plan-21dec-20jan) нет; без решения Димы новая сборка не делается (как 23, 25, 26 и 27.12). HE: голоса F5 нет (Hugging_face без входа). Внимание: анонс в drop v2 (31.12) обещает эту тему на 01.01; если Дима даст ок на 31.12 без сборки 01.01, анонс в drop v2 надо заменить или собрать Т212.
Статистика: см. срез 29.12 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (дата прошла), 31.12 HE и EN drop v2 (все ждут ок).

## 30.12 ночью: D+3 (Сб 02.01, Ин02 «10 учеников за 10 минут») не собран
Сегодня Ср 30.12: рилсов с ок нет, публиковать нечего (HE Сб06 «Анат Лелиор: первый сезон» ⚑ и EN И11 «титул 2026 на Пайплайне» ⚑ не собраны, факты ждут подтверждения Димы). При ок EN 30.12 ушёл бы по тесту k=69, ночной около 22:15.
D+3 (Сб 02.01): HE и EN Ин02 «10 учеников за 10 минут: разбор после урока» (рубрика «Инструкторы», продукт) не собраны, готовой сборки нет. 6 сборок ждут ок 68 дней, ответа на пункт 2 «Что нужно от Димы» (content-plan-21dec-20jan) нет; без решения Димы новая сборка не делается (как 23, 25, 26, 27 и 29.12).
Вне ночной сборки 29.12 вышел HE рилс Dhh2WPHBwlD (задняя нога и поворот), цифры в срезе 30.12 reel-learnings.md.
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (дата прошла), 31.12 HE и EN drop v2 (ждут ок; анонс в них обещает Т212 на 01.01, которая не собрана).

## 31.12 ночью: D+3 (Вс 03.01) не собран
Сегодня Чт 31.12: HE и EN drop v2 (Б04) ждут ок Димы, публиковать нечего. При ок HE выходит пробным утром; EN уйдёт по тесту k=70, дневной около 14:15.
D+3 (Вс 03.01): HE Л01 «смола на ногах: масло, а не растворитель» ⚑ (есть старая сборка tar_he, факт ждёт подтверждения Димы, «Что нужно от Димы» п. 3, HE 14) и EN Т110 «грудь вверх при гребле» (нужна своя съёмка «так / не так», п. 5) не собраны. 6 сборок ждут ок 69 дней, ответа на пункт 2 нет; без решения Димы новая сборка не делается (как 23, 25, 26, 27, 29 и 30.12). При ок EN 03.01 ушёл бы по тесту k=73, ночной около 22:15.
Вне ночной сборки 30.12 в EN вышел рилс DhkuDrziS3j (грудь и взгляд при входе в волну), цифры в срезе 31.12 reel-learnings.md. Тема близка к EN Т110 на 03.01: если Дима решит собирать, Т110 надо развести с ним.
Статистика: см. срез 31.12 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3 (дата прошла), 27.12 HE и EN dropin v2 (дата прошла), 31.12 HE и EN drop v2 (ждут ок; анонс обещает Т212 на 01.01, не собрана).

## 01.01 ночью: D+3 (Пн 04.01) не собран
Сегодня Пт 01.01: рилсов с ок нет, публиковать нечего (HE и EN Т212 «одна цель на год» не собраны). При ок EN 01.01 ушёл бы по тесту k=71, ночной около 22:15. Drop v2 (31.12) ждёт ок, дата прошла; его анонс обещает Т212 на 01.01, при выпуске в другой день анонс надо заменить.
D+3 (Пн 04.01): HE Г07 «Холодно и рано: как встать зимой» (сезон) и EN Е25 «Backdoor Shootout: старт окна на Пайплайне» ⚑ (даты и формат ждут подтверждения Димы, «Что нужно от Димы» п. 3, EN 15) не собраны. 6 сборок ждут ок 70 дней, ответа на пункт 2 нет; без решения Димы новая сборка не делается (как 23, 25, 26, 27, 29, 30 и 31.12). При ок EN 04.01 ушёл бы по тесту k=74, дневной около 14:15.
Статистика: см. срез 01.01 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3, 27.12 HE и EN dropin v2, 31.12 HE и EN drop v2 (даты прошли, все ждут ок).

## 02.01 ночью: D+3 (Вт 05.01) не собран
Сегодня Сб 02.01: рилсов с ок нет, публиковать нечего (HE и EN Ин02 «10 учеников за 10 минут» не собраны). При ок EN 02.01 ушёл бы по тесту k=72, дневной около 14:15.
D+3 (Вт 05.01): HE и EN Б28 «унесло от берега: доска твой плот, сигнал рукой» ⚑ (факт «что делать, если унесло» ждёт подтверждения Димы, «Что нужно от Димы» п. 3, HE 16 и EN 16; для HE нужен кадр доски и человека далеко от берега, п. 5) не собраны. 6 сборок ждут ок 71 день, ответа на пункт 2 нет; без решения Димы новая сборка не делается (как 23, 25, 26, 27, 29, 30, 31.12 и 01.01). При ок EN 05.01 ушёл бы по тесту k=75, ночной около 22:15.
Статистика: см. срез 02.01 в reel-learnings.md.
Запас: 24.12 HE и EN sets v3, 27.12 HE и EN dropin v2, 31.12 HE и EN drop v2 (даты прошли, все ждут ок).
