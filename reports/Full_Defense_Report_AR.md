# التقرير الشامل ودليل المناقشة — مشروع Metro Dash 2D (Subway Endless Runner)

> [!TIP]
> التقرير ده معمول عشان يكون مرجعك الكامل للمذاكرة والمناقشة: بيشرح **الفكرة العامة والهيكل المعماري**، وبعدين بيشرح **كل ملف سطر بسطر** بدون اختصار، وفي الآخر **بنك أسئلة المناقشة وتعديلات الـ Live Coding** عشان تكون جاهز لأي سؤال من الدكتور أو المعيد.

---

## 1. الفكرة العامة للعبة (General Game Concept)

**Metro Dash 2D** هي لعبة **Endless Runner (جري لا نهائي)** ثنائية الأبعاد بمنظور علوي (**Top-Down 2D**) مبنية بالكامل بلغة **Python 3** ومكتبة **Pygame** فقط (بدون أي محركات ألعاب خارجية).

### فكرة اللعب (Gameplay Loop)
- اللاعب بيجري باستمرار على **3 حارات سكك حديد (3 Lanes)**: شمال (`0`)، وسط (`1`)، يمين (`2`).
- العوائق بتنزل من أعلى الشاشة تجاه اللاعب، وهي نوعين:
  1. **قطارات (`train`)**: طويلة وسريعة (`+2.0` سرعة إضافية) و**لا يمكن القفز فوقها** — لازم تغير الحارة عشان تتفاداها.
  2. **حواجز منخفضة (`barrier`)**: قصيرة وسرعتها عادية و**يمكن القفز فوقها** (أو تغيير الحارة).
- في نفس الوقت، بتظهر عناصر قابلة للجمع (**Collectibles**):
  1. **العملات الذهبية (`Coin`)**: بتظهر في صفوف (2 إلى 4 عملات) في حارة فاضية، وكل عملة بتزود السكور `+10` نقاط وعداد العملات `+1`.
  2. **درع الحماية (`PowerUp` / Shield)**: بيظهر كل 9 ثوانٍ وبيحمي اللاعب لمدة **5 ثوانٍ** أو بيمتص **خبطة واحدة** بدل ما يخسر حياة.
- **الصعوبة المتدرجة (Progressive Difficulty)**: كل ما تجري أكتر، سرعة التمرير (`scroll_speed`) بتزيد تدريجيًا من `5.0` لحد `12.5`، ومعدل ظهور العوائق بيتسارع، وفرصة ظهور **عائقين في نفس اللحظة** بتظهر بعد سرعة `6.5` (مع ضمان إن فيه حارة واحدة على الأقل دايمًا مفتوحة).
- **نظام الأرواح والمناعة المؤقتة**: اللاعب بيبدأ بـ **3 أرواح (`MAX_LIVES = 3`)**. لما يخبط في عائق بياخد **مناعة مؤقتة (Invincibility)** لمدة `1.5` ثانية مع تأثير وميض (Blink) عشان ما يخسرش الـ 3 أرواح في نفس الخبطة. لما الأرواح توصل `0` بننتقل لشاشة `GAME_OVER`.

---

## 2. الهيكل المعماري وتدفق اللعبة (Architecture & Flow)

المشروع مقسّم بأسلوب برمجة كائنية (**OOP**) ومعمارية نظيفة (**Separation of Concerns**) على **6 ملفات Python**:

```mermaid
flowchart TD
    Main["main.py (Entry Point & 60 FPS Loop)"] --> Game["game.py (Game Controller & State Machine)"]
    Main --> Settings["settings.py (Constants, Colors, Paths)"]
    Game --> Settings
    Game --> Player["player.py (Player Movement, Jump, Shield)"]
    Game --> Obstacle["obstacle.py (Trains & Barriers)"]
    Game --> Coin["coin.py (Coins & Shield PowerUps)"]
    Player --> Settings
    Obstacle --> Settings
    Coin --> Settings
```

### مخطط حالات اللعبة (Game State Machine)

```mermaid
stateDiagram-v2
    [*] --> MENU
    MENU --> PLAYING : "ENTER / SPACE / Start Button"
    MENU --> [*] : "ESC / Exit Button"
    PLAYING --> PAUSED : "P / Pause Button"
    PAUSED --> PLAYING : "P / SPACE / Resume Button"
    PAUSED --> PLAYING : "R / Restart Button (reset_game)"
    PAUSED --> MENU : "ESC"
    PLAYING --> GAME_OVER : "lives <= 0"
    GAME_OVER --> PLAYING : "R / ENTER / Restart Button (reset_game)"
    GAME_OVER --> MENU : "M / Main Menu Button"
    GAME_OVER --> [*] : "ESC / Exit Button"
```

### خريطة تحقيق متطلبات المادة (Requirements Mapping)

| # | المتطلب في ملف المشروع | المسؤول (حسب الـ PDF) | فين متنفذ في الكود؟ |
| :-: | :--- | :--- | :--- |
| 1 | Drawing Shapes & Colors | Student 1 | [settings.py](file:///d:/ACU/CG/SubWay_Project/settings.py#L23-L37), [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L378-L453) (`draw_tracks`, `draw_hud`, `draw_button`), [player.py](file:///d:/ACU/CG/SubWay_Project/player.py#L120-L165), [obstacle.py](file:///d:/ACU/CG/SubWay_Project/obstacle.py#L55-L83), [coin.py](file:///d:/ACU/CG/SubWay_Project/coin.py#L52-L98) |
| 2 | Object Movement & Animation | Student 1 | [main.py](file:///d:/ACU/CG/SubWay_Project/main.py#L28-L40) (`Clock`, 60 FPS), [player.py](file:///d:/ACU/CG/SubWay_Project/player.py#L63-L99) (Smooth lane slide, Sine jump, Running feet), [coin.py](file:///d:/ACU/CG/SubWay_Project/coin.py#L40-L92) (Spin & Pulse), [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L263) (`track_offset % 50`) |
| 3 | Keyboard Control & Interactive Game | Student 2 | [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L127-L205) (`handle_events`, `handle_key_down`, `handle_mouse_click`) |
| 4 | Obstacles & Collision Detection | Student 2 | [obstacle.py](file:///d:/ACU/CG/SubWay_Project/obstacle.py), [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L207-L248) (Spawning), [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L317-L376) (`check_collisions` بـ `colliderect`) |
| 5 | Display Text (`pygame.font`) | Student 3 | [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L23-L27) وجميع دوال `draw_hud` / `draw_menu` / `draw_pause` / `draw_game_over` |
| 6 | Score System | Student 3 | [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L40-L43), [L266](file:///d:/ACU/CG/SubWay_Project/game.py#L266) (Distance), [L325-L326](file:///d:/ACU/CG/SubWay_Project/game.py#L325-L326) (Coins), [L370-L371](file:///d:/ACU/CG/SubWay_Project/game.py#L370-L371) (`high_score`) |
| 7 | Game States | Student 3 | [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L21) (`MENU`, `PLAYING`, `PAUSED`, `GAME_OVER`) |
| 8 | Complete Game | Student 3 | التكامل الكامل بين الـ 6 ملفات + `reset_game` + HUD + Restart |
| **Bonus** | Sound Effects (`pygame.mixer`) | Bonus | [main.py](file:///d:/ACU/CG/SubWay_Project/main.py#L18-L21), [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L72-L111) (`coin.wav`, `jump.wav`, `crash.wav`, `powerup.wav`) |

---

## 3. الشرح التفصيلي للكود — ملف بملف وسطر بسطر

### الملف الأول: [settings.py](file:///d:/ACU/CG/SubWay_Project/settings.py) (81 سطر)
ملف مركزي لتخزين كل الثوابت (**Constants**) عشان لو حبينا نعدل أي رقم (سرعة، لون، حجم، توقيت) نعدله من مكان واحد بدون ما ندور في الكود كله (**Single Source of Truth**).

| السطور | الكود / المفهوم | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **1–6** | Docstring | تعليق توثيقي بيشرح وظيفة الملف. |
| **8** | `import os` | استيراد مكتبة `os` للتعامل مع مسارات الملفات بطريقة تشتغل على Windows و Linux و macOS. |
| **10–14** | `SCREEN_WIDTH = 800`<br>`SCREEN_HEIGHT = 600`<br>`FPS = 60`<br>`GAME_TITLE = "..."` | أبعاد النافذة الثابتة (`800×600` حسب متطلبات المادة)، معدل الفريمات المستهدف `60` فريم في الثانية، وعنوان النافذة. |
| **16–21** | `LANE_CENTERS = [255, 400, 545]`<br>`LANE_WIDTH = 130`<br>`TRACK_LEFT = 190`, `TRACK_RIGHT = 610` | إحداثيات الـ `X` لمنتصف كل حارة من الـ 3 حارات (الفرق بين كل حارة والتانية `145` بكسل، ومتمركزين حوالين منتصف الشاشة `400`). `TRACK_LEFT` و `TRACK_RIGHT` حدود منطقة القضبان. |
| **23–37** | `WHITE`, `BLACK`, `DARK_BG`, ... `DARK_PANEL` | تعريف كل الألوان المستخدمة بصيغة **RGB Tuples** `(Red, Green, Blue)` من `0` لـ `255` (مثل الأصفر للعملات، الأحمر للأرواح والخطر، الأخضر للأزرار، التركواز `TEAL` للدرع). |
| **39–45** | `PLAYER_WIDTH = 56`, `PLAYER_HEIGHT = 56`<br>`PLAYER_Y = 485`<br>`LANE_SWITCH_SPEED = 14`<br>`JUMP_DURATION = 36`<br>`MAX_LIVES = 3` | أبعاد اللاعب (`56×56`)، مكانه الرأسي الثابت (`y = 485` قرب أسفل الشاشة)، سرعة تنقله الأفقي بين الحارات (`14` بكسل/فريم)، مدة القفزة (`36` فريم = `36 / 60 = 0.6` ثانية)، وأقصى عدد أرواح (`3`). |
| **47–50** | `BASE_SCROLL_SPEED = 5.0`<br>`MAX_SCROLL_SPEED = 12.5`<br>`SPEED_INCREMENT = 0.0015` | سرعة التمرير الابتدائية (`5` بكسل/فريم)، السرعة القصوى (`12.5` = `2.5x`)، ومقدار الزيادة التدريجية في كل فريم (`0.0015`). |
| **52–58** | `TRAIN_WIDTH = 86`, `TRAIN_HEIGHT = 170`<br>`BARRIER_WIDTH = 82`, `BARRIER_HEIGHT = 34`<br>`COIN_SIZE = 34`, `POWERUP_SIZE = 38` | أبعاد القطار (طويل `170` بكسل)، الحاجز (قصير `34` بكسل)، العملة (`34×34`)، والدرع (`38×38`). |
| **60–64** | `OBSTACLE_SPAWN_MS = 1150`<br>`COIN_SPAWN_MS = 750`<br>`POWERUP_SPAWN_MS = 9000`<br>`SHIELD_DURATION_MS = 5000` | الفواصل الزمنية بالمللي ثانية (`ms`): العائق بيظهر مبدئيًا كل `1.15` ثانية، العملات كل `0.75` ثانية، الدرع كل `9` ثوانٍ، ومدة الدرع `5` ثوانٍ. |
| **66–69** | `BASE_DIR = os.path.dirname(os.path.abspath(__file__))`<br>`IMAGES_DIR`, `SOUNDS_DIR` | بيجيب المسار المطلق لمجلد المشروع ديناميكيًا بحيث اللعبة تشتغل من أي Working Directory بدون ما يحصل `FileNotFoundError`. |
| **71–81** | `PLAYER_IMAGE_PATH` ... `POWERUP_SOUND_PATH` | دمج المسارات بـ `os.path.join` لكل الصور الـ 6 (`player`, `train`, `barrier`, `coin`, `powerup`, `background`) والأصوات الـ 4 (`coin`, `jump`, `crash`, `powerup`). |

---

### الملف الثاني: [main.py](file:///d:/ACU/CG/SubWay_Project/main.py) (46 سطر)
نقطة البداية (**Entry Point**) المسؤولة عن تشغيل Pygame وإدارة حلقة اللعبة الرئيسية (**Main Game Loop**).

| السطور | الكود | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **1–6** | Docstring | شرح دور الملف: تهيئة Pygame وإنشاء نافذة `800×600` وتشغيل الـ Game Loop بسرعة 60 FPS. |
| **8–10** | `import pygame`, `import settings`, `from game import Game` | استيراد مكتبة Pygame، ملف الإعدادات، وكلاس `Game` المتحكم الرئيسي. |
| **13–15** | `def main():` ثم `pygame.init()` | تعريف دالة التشغيل الرئيسية وتهيئة كل وحدات Pygame (الرسومات، الخطوط، الأحداث، إلخ). |
| **17–21** | `try: pygame.mixer.init() except pygame.error: pass` | تهيئة محرك الصوت داخل `try/except` عشان لو الجهاز مفيهوش كارت صوت أو سماعة اللعبة ما تعملش Crash وتكمل شغالة عادي بدون صوت (**Defensive Programming**). |
| **24–25** | `screen = pygame.display.set_mode((...))`<br>`pygame.display.set_caption(settings.GAME_TITLE)` | إنشاء سطح الشاشة الرئيسي (`Surface`) بمقاس `800×600` وتعيين اسم اللعبة في شريط العنوان. |
| **28** | `clock = pygame.time.Clock()` | إنشاء كائن الساعة للتحكم في معدل الإطارات (FPS) وحساب الزمن المنقضي بين كل فريم والتاني. |
| **31** | `game = Game(screen)` | إنشاء كائن اللعبة وتمرير `screen` ليه عشان يرسم عليه. |
| **34** | `while game.running:` | بداية الـ **Game Loop** الرئيسية؛ بتفضل شغالة طول ما `game.running == True`. |
| **35** | `dt_ms = clock.tick(settings.FPS)` | تثبيت سرعة اللعبة على حد أقصى `60` فريم/ثانية، وإرجاع عدد المللي ثانية اللي عدّت من آخر فريم (`dt_ms` ≈ `16.6ms`) لاستخدامها في المؤقتات. |
| **36** | `events = pygame.event.get()` | سحب كل الأحداث الجديدة من طابور Pygame (ضغطات الكيبورد، كليكات الماوس، زرار إغلاق النافذة). |
| **38–40** | `game.handle_events(events)`<br>`game.update(dt_ms)`<br>`game.draw()` | النمط القياسي لأي لعبة (**Events → Update → Draw**): أولاً قراءة المدخلات، ثانياً تحديث المنطق والحركة والتصادم، ثالثاً رسم الإطار الجديد. |
| **42** | `pygame.quit()` | إغلاق وحدات Pygame وتحرير موارد الذاكرة والشاشة بشكل نظيف بعد الخروج من الـ Loop. |
| **45–46** | `if __name__ == "__main__": main()` | يضمن إن دالة `main()` تشتغل فقط لو شغلنا `main.py` مباشرة، وماتشتغلش تلقائيًا لو حد عمل `import main`. |

---

### الملف الثالث: [player.py](file:///d:/ACU/CG/SubWay_Project/player.py) (165 سطر)
يمثل شخصية اللاعب (**Player Class**): تنقله السلس بين الحارات، القفز الوهمي ثلاثي الأبعاد، حركة الأقدام، المناعة المؤقتة، والدرع.

| السطور | الكود / الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **8–10** | `import math, pygame, settings` | استيراد `math` عشان نستخدم `math.sin` في القفز وحركة الأقدام. |
| **13–23** | `class Player:` → `__init__(self, image)` | **18:** بيبدأ في الحارة الوسطى (`lane_index = 1`).<br>**19–20:** تخزين `self.x` و `self.y` كـ `float` لحركة ناعمة.<br>**21–23:** حفظ العرض والارتفاع والصورة المحملة. |
| **25–38** | متغيرات الحالة في `__init__` | **26–28:** حالة القفز (`is_jumping`, `jump_frame`, `jump_scale = 1.0`).<br>**31:** `anim_timer = 0` لتحريك الحذاء.<br>**34:** `invincible_timer = 0` لمؤقت المناعة بعد الاصطدام.<br>**37–38:** `has_shield = False` و `shield_timer = 0` لحالة الدرع. |
| **40–43** | `move_left(self)` | لو اللاعب مش في أقصى اليسار (`lane_index > 0`)، ينقص `lane_index` بواحد. (يمنع الخروج بره القضبان). |
| **45–48** | `move_right(self)` | لو اللاعب مش في أقصى اليمين (`lane_index < len(LANE_CENTERS) - 1` يعني `< 2`)، يزود `lane_index` بواحد. |
| **50–56** | `jump(self)` | لو اللاعب مش بيقفز حاليًا (`not self.is_jumping`)، يفعّل `is_jumping = True` ويصفّر `jump_frame = 0` ويرجع `True` (عشان `Game` يشغل صوت القفز). لو كان بالفعل في الهواء يرجع `False` (يمنع الـ Double Jump). |
| **58–61** | `activate_shield(self)` | يشغّل الدرع (`has_shield = True`) ويضبط المؤقت على `SHIELD_DURATION_MS` (5000ms = 5 ثوانٍ). |
| **63–73** | `update(self, dt_ms)` — **1. التنقل السلس بين الحارات** | **66–67:** يحسب الحارة المستهدفة `target_x` والفرق `diff = target_x - self.x`.<br>**68–69:** لو المسافة المتبقية أقل من أو تساوي `LANE_SWITCH_SPEED` (`14`) يثبت `self.x = float(target_x)` مباشرة عشان مايحصلش اهتزاز (Overshooting).<br>**70–73:** غير كده يتحرك `±14` بكسل تجاه الهدف. |
| **75–85** | `update` — **2. حركة القفز (Sine Arc)** | **77–78:** يزود `jump_frame` ويحسب نسبة التقدم `progress = jump_frame / 36` (من `0.0` إلى `1.0`).<br>**79–82:** لو `progress >= 1.0` تنتهي القفزة ويرجع `jump_scale = 1.0`.<br>**85:** غير كده: `jump_scale = 1.0 + 0.35 * math.sin(progress * math.pi)`. لأن $\sin(0) = 0$ و $\sin(\pi/2) = 1$ و $\sin(\pi) = 0$، فاللاعب بيكبر بنعومة لحد `1.35x` في قمة القفزة ويرجع `1.0x` عند الهبوط! |
| **87–99** | `update` — **3 و 4 و 5 (المؤقتات)** | **88:** زيادة `anim_timer` بواحد كل فريم.<br>**91–92:** إنقاص `invincible_timer` بـ `dt_ms` مع `max(0, ...)` عشان مايبقاش سالب.<br>**95–99:** إنقاص `shield_timer` بـ `dt_ms`، ولو وصل `<= 0` يطفّي الدرع. |
| **101–112** | `get_rect(self)` | يرجع مستطيل التصادم (**Hitbox**)، لكنه **أصغر من حجم الصورة** بمقدار `margin_x = 10` و `margin_y = 10` من كل ناحية (يعني `36×36` بدل `56×56`) عشان التصادم يكون عادل وميحسش اللاعب إنه خبط وهو ما لمسش العائق (**Forgiving Hitbox**). |
| **114–118** | `draw(self, screen)` — **تأثير الوميض** | لو `invincible_timer > 0`، المعادلة `(invincible_timer // 100) % 2 == 0` بتبدل بين `True` و `False` كل `100ms`؛ لما تكون `True` بيعمل `return` فما بيرسمش اللاعب في الفريم ده، وده بيصنع تأثير الـ **Blink / Flash**. |
| **120–122** | `draw` — **الظل الأرضي** | رسم شكل بيضاوي غامق `(20, 22, 30)` تحت اللاعب؛ مهم جدًا إنه ثابت على الأرض حتى وقت القفز عشان يدي إحساس بصري بالارتفاع. |
| **124–130** | `draw` — **حركة الأقدام** | لو اللاعب على الأرض (`not self.is_jumping`)، بنحسب `step = math.sin(anim_timer * 0.35) * 7`؛ الرجل الشمال تتحرك `+step` واليمين `-step` (عكس بعض) فيظهر كأنه بيجري فعلاً! |
| **132–141** | `draw` — **رسم اللاعب وتكبير القفز** | **133–134:** حساب العرض والارتفاع الجدد بضربهم في `jump_scale`.<br>**136:** `jump_offset_y = int((jump_scale - 1.0) * 35)` بيرفع اللاعب لفوق شوية أثناء القفز لتعزيز الإحساس بالوثبة.<br>**138–141:** تكبير الصورة بـ `pygame.transform.smoothscale` وتوسيطها عند `(x, y - jump_offset_y)` ورسمها بـ `screen.blit`. |
| **142–155** | `draw` — **Fallback Shapes** | لو `self.image is None` (الصورة اتمسحت أو ماحملتش)، يرسم اللاعب بدائرتين (زرقاء للجسم وحمراء للرأس) بـ `pygame.draw.circle` عشان اللعبة تفضل شغالة. |
| **157–165** | `draw` — **حلقة الدرع** | لو `self.has_shield`، يرسم دائرة مفرغة سمكها `3` بكسل بلون تركواز (`settings.TEAL`) حوالين اللاعب بنصف قطر `0.68 * draw_w`. |

---

### الملف الرابع: [obstacle.py](file:///d:/ACU/CG/SubWay_Project/obstacle.py) (83 سطر)
يمثل العوائق (**Obstacle Class**): سواء قطار (`train`) أو حاجز (`barrier`).

| السطور | الكود / الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **11–19** | `class Obstacle:` → `__init__(self, lane_index, obstacle_type, image, y_offset=0)` | تخزين رقم الحارة، نوع العائق (`"train"` أو `"barrier"`), الصورة، وتحديد `self.x` من `settings.LANE_CENTERS[lane_index]`. |
| **20–29** | تحديد خصائص النوع | لو `"train"`: حجم `86×170`، سرعة إضافية `extra_speed = 2.0` (لأن القطار جاي عكس اتجاهك!)، و `can_jump_over = False`.<br>لو `"barrier"`: حجم `82×34`، `extra_speed = 0.0` (ثابت على القضبان)، و `can_jump_over = True`. |
| **31–32** | `self.y = float(-self.height - y_offset)` | بيبدأ فوق الحافة العلوية للشاشة بمقدار طوله بالسالب، عشان يدخل الشاشة بسلاسة وميظهرش فجأة (No Pop-in). |
| **34–36** | `update(self, scroll_speed)` | يحرك العائق لأسفل بإضافة `scroll_speed + self.extra_speed` على `self.y`. |
| **38–40** | `is_off_screen(self)` | يرجع `True` لما العائق يتخطى أسفل الشاشة بـ `40` بكسل (`y > 640`) عشان نحذفه من الذاكرة. |
| **42–51** | `get_rect(self)` | يرجع Hitbox أصغر بـ `6` بكسل من كل جانب (`margin_x = 6`, `margin_y = 6`) لعدالة التصادم. لاحظ إن `self.y` هنا هو الحافة العلوية (**Top**) للعائق، بينما `self.x` هو المنتصف الأفقي (**Center X**). |
| **53–68** | `draw(self, screen)` — **كشافات القطار** | لو العائق `"train"`، بيرسم مثلثين (شعاعين ضوء) قدام القطار باستخدام `pygame.draw.polygon` بلون أصفر مطفي `(72, 74, 58)` لتعزيز الشكل البصري وإظهار استخدام `pygame.draw.polygon`. |
| **70–72** | `draw` — **رسم الصورة** | لو الصورة موجودة، بيجيب `get_rect(midtop=(int(self.x), int(self.y)))` ويرسمها بـ `blit`. |
| **73–83** | `draw` — **Fallback Shapes** | لو الصورة مش موجودة، يرسم مستطيل بحواف دائرية (`border_radius=8`) أحمر للقطار أو برتقالي للحاجز مع إطار أبيض سمكه `2`. |

---

### الملف الخامس: [coin.py](file:///d:/ACU/CG/SubWay_Project/coin.py) (98 سطر)
يحتوي على كلاسين للعناصر القابلة للجمع: `Coin` (العملات) و `PowerUp` (درع الحماية).

| السطور | الكود / الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **11–20** | `class Coin:` → `__init__` | يحفظ الحارة، `x` من `LANE_CENTERS`، `y` كـ `float`، الحجم `34`، الصورة، وعداد الأنيميشن `anim_timer = 0`. |
| **22–25** | `Coin.update(self, scroll_speed)` | ينزل العملة لأسفل بـ `scroll_speed` ويزود `anim_timer` بواحد كل فريم. |
| **27–29** | `Coin.is_off_screen(self)` | يرجع `True` لو `self.y > SCREEN_HEIGHT + 40`. |
| **31–38** | `Coin.get_rect(self)` | يرجع `pygame.Rect` متمركز حوالين `(self.x, self.y)` بحجم `34×34` (بدون تصغير لأننا عايزين جمع العملات يكون سهل ومريح للاعب!). |
| **40–57** | `Coin.draw(self, screen)` — **خدعة الدوران** | **43:** `spin_factor = 0.55 + 0.45 * abs(math.cos(anim_timer * 0.12))` — قيمة بتتراوح بسلاسة بين `0.55` و `1.0`.<br>**44–45:** نضرب العرض في `spin_factor` (بحد أدنى `8` بكسل) ونسيب الارتفاع ثابت، فيبان كأن العملة بتلف حوالين محورها!<br>**47–57:** لو الصورة موجودة بنعملها `smoothscale` ونرسمها متمركزة، وإلا نرسم شكل بيضاوي أصفر (`pygame.draw.ellipse`). |
| **60–69** | `class PowerUp:` → `__init__` | نفس فكرة `Coin` لكن بحجم `38` وعداد `pulse_timer = 0` لتأثير النبض. |
| **71–87** | `PowerUp.update`, `is_off_screen`, `get_rect` | تحريك لأسفل مع `scroll_speed`، زيادة `pulse_timer`، فحص الخروج من الشاشة، وإرجاع مستطيل التصادم المتمركز. |
| **89–98** | `PowerUp.draw(self, screen)` — **هالة النبض** | **91–92:** حساب نصف قطر الهالة `aura_radius = int(size * 0.6 + 4 * math.sin(pulse_timer * 0.15))` ورسم دائرة تركواز مفرغة بتكبر وتصغر كأنها بتنبض.<br>**94–98:** رسم صورة الـ PowerUp في المنتصف، أو دائرة تركواز كـ Fallback. |


---

### الملف السادس: [game.py](file:///d:/ACU/CG/SubWay_Project/game.py) (540 سطر)
العقل المدبر للعبة (**Game Controller**): يدير حالات اللعبة الأربع، تحميل الصور والأصوات، المدخلات (كيبورد وماوس)، توليد العوائق والعملات، التصادم، السكور، ورسم كل الطبقات والشاشات.

#### 1. التهيئة (`__init__`) — السطور 1–60
| السطور | الكود / القسم | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **7–12** | Imports | استيراد `random` (للعشوائية في الحارات والعوائق)، `pygame`، `settings`، والكلاسات: `Player`, `Obstacle`, `Coin`, `PowerUp`. |
| **18–21** | `self.screen`, `self.running = True`, `self.state = "MENU"` | حفظ الشاشة، ضبط علامة استمرار اللعبة `running = True`، والبدء في حالة القائمة الرئيسية `"MENU"`. |
| **23–27** | `title_font`, `heading_font`, `hud_font`, `small_font` | إنشاء 4 أحجام من خط `arial` باستخدام `pygame.font.SysFont` (مقاسات `48`, `30`, `22`, `18`) لعرض العناوين والنصوص والـ HUD. |
| **29–32** | `self.images = {}`, `self.sounds = {}`, `self.load_assets()` | إنشاء قاموسين لتخزين الصور والأصوات ثم استدعاء `load_assets()` لتحميلها مرة واحدة فقط عند بداية البرنامج (وليس داخل الـ Game Loop عشان الأداء!). |
| **34–38** | `self.player`, `self.obstacles`, `self.coins`, `self.powerups` | إنشاء كائن اللاعب، وقوائم فارغة لتخزين كل العوائق والعملات والدروع النشطة حاليًا على الشاشة. |
| **40–45** | عدادات اللعبة | `score = 0`, `coin_count = 0`, `high_score = 0` (أعلى سكور في الجلسة), `lives = 3`, `scroll_speed = 5.0`, `track_offset = 0.0` (إزاحة الفلنكات الخشبية). |
| **47–50** | مؤقتات التوليد (Spawn Timers) | `obstacle_timer`, `coin_timer`, `powerup_timer` — بتتراكم فيها قيمة `dt_ms` لتحديد وقت ظهور كل عنصر. |
| **52–60** | مستطيلات الأزرار (`pygame.Rect`) | تعريف 8 أزرار قابلة للضغط بالماوس (`start_btn`, `menu_exit_btn`, `pause_btn`, `resume_btn`, `pause_restart_btn`, `restart_btn`, `gameover_menu_btn`, `gameover_exit_btn`) بإحداثيات `(x, y, width, height)`. |

#### 2. تحميل الأصول وإعادة التشغيل (`load_*`, `play_sound`, `reset_game`) — السطور 62–125
| السطور | الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **62–70** | `load_image(self, path, size=None)` | يحمل الصورة بـ `pygame.image.load(path).convert_alpha()` (للحفاظ على الشفافية وتسريع الرسم)، ولو محدد `size` بيعيد تحجيمها بنعومة بـ `smoothscale`. لو حصل `pygame.error` يرجع `None` عشان يشتغل الـ Fallback. |
| **72–79** | `load_sound(self, path)` | يتأكد أولاً إن `pygame.mixer.get_init() is not None`، ثم يحمل ملف الـ WAV كـ `pygame.mixer.Sound(path)`. لو فشل يرجع `None` بأمان. |
| **81–105** | `load_assets(self)` | يملأ `self.images` بالـ 6 صور بمقاساتها من `settings`، ويملأ `self.sounds` بالـ 4 مؤثرات صوتية. |
| **107–111** | `play_sound(self, name)` | يجيب الصوت من القاموس بـ `.get(name)`، ولو موجود (`is not None`) يشغله بـ `sound.play()`. |
| **113–125** | `reset_game(self)` | يصفر كل حاجة لجولة جديدة: ينشئ `Player` جديد، يفضي القوائم الثلاث، يصفر `score`, `coin_count`, المؤقتات، ويرجع `lives = 3` و `scroll_speed = 5.0`. **لاحظ:** لا يصفر `self.high_score` عشان يفضل محفوظ بين الجولات! |

#### 3. معالجة المدخلات (`handle_events`, `handle_key_down`, `handle_mouse_click`) — السطور 127–205
| السطور | الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **127–138** | `handle_events(self, events)` | يلف على كل الأحداث:<br>- لو `pygame.QUIT` (ضغط `X`): يخلي `self.running = False` ويخرج فورًا.<br>- لو `pygame.KEYDOWN`: ينادي `handle_key_down(event.key)`.<br>- لو `pygame.MOUSEBUTTONDOWN` وزرار الماوس الأيسر (`event.button == 1`): ينادي `handle_mouse_click(event.pos)`. |
| **140–176** | `handle_key_down(self, key)` | يتصرف حسب `self.state`:<br>- **`MENU` (142–147):** `ENTER` أو `SPACE` → `reset_game()` و `"PLAYING"`؛ `ESC` → خروج.<br>- **`PLAYING` (149–158):** `LEFT`/`A` → شمال؛ `RIGHT`/`D` → يمين؛ `UP`/`W`/`SPACE` → قفز (ولو نجح يشغل صوت `"jump"`)؛ `P` → `"PAUSED"`.<br>- **`PAUSED` (160–167):** `P`/`SPACE` → استئناف؛ `R` → إعادة تشغيل؛ `ESC` → رجوع للقائمة.<br>- **`GAME_OVER` (169–176):** `R`/`ENTER` → لعب مجددًا؛ `M` → القائمة الرئيسية؛ `ESC` → خروج. |
| **178–205** | `handle_mouse_click(self, pos)` | يفحص لو نقطة ضغط الماوس `pos` جوا مستطيل أي زرار باستخدام `btn_rect.collidepoint(pos)` حسب الحالة الحالية (`MENU`, `PLAYING`, `PAUSED`, `GAME_OVER`). |

#### 4. توليد العوائق والعناصر (`spawn_obstacles`, `spawn_coins`, `spawn_powerup`) — السطور 207–248
| السطور | الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **207–228** | `spawn_obstacles(self)` | **212–213:** ينشئ قائمة الحارات `[0, 1, 2]` ويعملها `random.shuffle`.<br>**216–218:** يختار عائق واحد (`count = 1`)، لكن لو السرعة عدّت `6.5` بنسبة `45%` بيختار عائقين (`count = 2`). **أبدًا مش 3!** وده بيضمن إن فيه حارة واحدة على الأقل دايمًا مفتوحة.<br>**220–228:** يختار أول `count` حارات من القائمة المخلوطة؛ لكل حارة بنسبة `45%` قطار وبنسبة `55%` حاجز، ويضيفه لـ `self.obstacles`. |
| **230–242** | `spawn_coins(self)` | **232:** يختار حارة عشوائية `0..2`.<br>**234–236:** يتأكد إنه مفيش عائق لسه نازل قريب من أعلى الشاشة (`obs.y < 140`) في نفس الحارة، عشان العملات ما تظهرش جوا القطار!<br>**238–242:** يولد صف من `2` إلى `4` عملات ورا بعض بمسافة رأسية `46` بكسل (`y_pos = -40 - i * 46`). |
| **244–248** | `spawn_powerup(self)` | يختار حارة عشوائية ويضيف كائن `PowerUp` فوق الشاشة عند `y = -50`. |

#### 5. التحديث المنطقي (`update`) — السطور 250–315
| السطور | الكود / المنطق | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **252–253** | `if self.state != "PLAYING": return` | تجميد المنطق تمامًا في حالات `MENU`, `PAUSED`, `GAME_OVER` بحيث اللعبة تقف مكانها عند الـ Pause. |
| **256–260** | تسارع السرعة التدريجي | يزود `scroll_speed` بـ `0.0015` كل فريم مع `min(MAX_SCROLL_SPEED, ...)` عشان ما تتخطاش `12.5`. |
| **263** | `self.track_offset = (self.track_offset + self.scroll_speed) % 50` | **خدعة التمرير اللانهائي**: المسافة بين كل فلنكة خشبية والتانية `50` بكسل؛ باستخدام باقي القسمة `% 50` بتلف القيمة من `0` لـ `49.9` وترجع `0` فيبان كأن القضبان بتمشي للأبد! |
| **266** | `self.score = self.score + 1` | زيادة السكور نقطة واحدة في كل فريم بقاء على قيد الحياة (60 نقطة في الثانية). |
| **269** | `self.player.update(dt_ms)` | تحديث حركة اللاعب، القفز، الأنيميشن، المناعة، والدرع. |
| **272–276** | توليد العوائق الديناميكي | يجمع `dt_ms` في `obstacle_timer`. الفاصل الزمني `current_spawn_ms` بيقل كل ما السرعة تزيد بالمعادلة `max(620, int(1150 - (scroll_speed - 5.0) * 65))` بحد أدنى `620ms`. لما المؤقت يوصل للحد، يصفره وينادي `spawn_obstacles()`. |
| **279–288** | توليد العملات والدروع | نفس فكرة المؤقت: كل `750ms` ينادي `spawn_coins()`، وكل `9000ms` ينادي `spawn_powerup()`. |
| **290–312** | تحديث وحذف الكائنات الخارجة | يلف على `obstacles` و `coins` و `powerups`: يحدث كل كائن بـ `.update(scroll_speed)`، ويحتفظ فقط بالكائنات اللي لسه على الشاشة (`not obj.is_off_screen()`) في قائمة جديدة `active_*` (لمنع تسرب الذاكرة **Memory Leak** وتجنب تعديل القائمة أثناء الدوران عليها). |
| **315** | `self.check_collisions()` | فحص كل التصادمات في الفريم الحالي. |

#### 6. كشف التصادم (`check_collisions`) — السطور 317–376
| السطور | الكود / المرحلة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **319** | `player_rect = self.player.get_rect()` | حساب Hitbox اللاعب مرة واحدة في بداية الدالة للأداء. |
| **321–330** | **1. تصادم العملات** | لو `player_rect.colliderect(coin.get_rect())`: يزود `coin_count += 1` و `score += 10` ويشغل صوت `"coin"` وما يضيفش العملة لـ `remaining_coins` (فتختفي). |
| **332–340** | **2. تصادم الدروع** | لو لمس `PowerUp`: ينادي `self.player.activate_shield()`، يشغل صوت `"powerup"`، ويحذف الـ PowerUp. |
| **342–376** | **3. تصادم العوائق (بترتيب الأولويات)** | لو `player_rect.colliderect(obs.get_rect())`:<br>1. **(347–349)** لو `obs.can_jump_over` (حاجز) واللاعب بيقفز (`is_jumping`): يتجاهل الخبطة ويبقي العائق!<br>2. **(352–354)** لو `invincible_timer > 0`: يتجاهل الخبطة ويبقي العائق.<br>3. **(357–362)** لو عنده درع (`has_shield`): يطفّي الدرع، يديله مناعة `1200ms`، يشغل صوت `"crash"`، ويحذف العائق (لأنه عمل `continue` من غير ما يضيفه لـ `remaining_obstacles`) بدون ما يخسر حياة!<br>4. **(365–373)** غير كده: يخسر حياة (`lives -= 1`)، ياخد مناعة `1500ms`، يشغل `"crash"`، ويحذف العائق. لو `lives <= 0`: يحدث `high_score` لو `score > high_score` ويحوّل الحالة إلى `"GAME_OVER"` ويعمل `return`. |

#### 7. دوال الرسم (`draw_*` و `draw`) — السطور 378–540
| السطور | الدالة | الشرح سطر بسطر |
| :--- | :--- | :--- |
| **378–414** | `draw_tracks(self)` | **380–386:** يرسم صورة الخلفية `background.png`، ولو مش موجودة يرسم خلفية غامقة ورصيفين يمين وشمال.<br>**389–398:** لكل حارة في `LANE_CENTERS`، يرسم الفلنكات الخشبية (`SLEEPER_COLOR`) بدءًا من `y = -50 + int(track_offset)` وبخطوة `50` بكسل لأسفل الشاشة.<br>**401–414:** يرسم قضيبين حديديين (`pygame.draw.line` بسمك `4`) على بُعد `±36` بكسل من منتصف كل حارة. |
| **416–445** | `draw_hud(self)` | يرسم الشريط العلوي (`height = 58`) بخط فاصل تركواز، ويعرض: `Score`، `Coins`، مضاعف السرعة `Speed: X.Xx`، دوائر الأرواح (أحمر للحياة المتبقية ورمادي للمفقودة)، مؤقت الدرع لو شغال بالثواني `(shield_timer + 999) // 1000` (التقريب لأعلى **Ceiling Division** عشان يعرض `5s`..`1s` وميعرضش `0s`)، وزرار `Pause (P)`. |
| **447–453** | `draw_button(self, rect, text, color)` | دالة مساعدة ترسم مستطيل بحواف دائرية (`border_radius=10`) وإطار أبيض، وتوسط النص بدقة في منتصف الزرار بـ `label.get_rect(center=rect.center)`. |
| **455–478** | `draw_menu(self)` | تنشئ طبقة نصف شفافة (`pygame.SRCALPHA` بلون `(15, 18, 28, 200)`) فوق القضبان، وتعرض اسم اللعبة، أزرار التحكم، `Best Score` (لو أكبر من `0`)، وزراري `Start Game` و `Exit`. |
| **480–492** | `draw_pause(self)` | طبقة شفافة `(15, 18, 28, 175)` فوق اللعب المتجمد + عنوان `PAUSED` + زراري `Resume` و `Restart`. |
| **494–514** | `draw_game_over(self)` | طبقة شفافة مائلة للأحمر الداكن `(25, 12, 16, 205)` + عنوان `GAME OVER` + الإحصائيات النهائية (`Final Score`, `Coins Collected`, `High Score`) + أزرار `Restart`, `Main Menu`, `Exit`. |
| **516–540** | `draw(self)` | **ترتيب الطبقات (Painter's Algorithm / Z-Order)**:<br>1. القضبان والخلفية (`draw_tracks`)<br>2. العملات (`coins`)<br>3. الدروع (`powerups`)<br>4. العوائق (`obstacles`)<br>5. اللاعب (`player`) — عشان لما ينط فوق حاجز يظهر فوقه!<br>6. واجهة المستخدم حسب الحالة (`HUD` / `MENU` / `PAUSED` / `GAME_OVER`).<br>7. **`pygame.display.flip()` (سطر 540)**: عرض الـ Back Buffer على الشاشة دفعة واحدة (Double Buffering) لمنع الـ Flickering. |

---

## 4. دليل الاستعداد الكامل للمناقشة (Ultimate Defense & Q&A Prep)

### أولاً: إزاي تقدم المشروع في 90 ثانية (Elevator Pitch)
> "مشروعنا هو **Metro Dash 2D**، لعبة Endless Runner ثنائية الأبعاد بمنظور Top-Down معموله بـ Python و Pygame فقط بدون أي محرك ألعاب. الكود مقسم بأسلوب OOP على 6 ملفات (`main`, `settings`, `game`, `player`, `obstacle`, `coin`) لتحقيق فصل المسؤوليات وسهولة التعديل.
> اللعبة فيها 3 حارات، نوعين عوائق (قطارات سريعة ما ينفعش تنط فوقها، وحواجز منخفضة ينفع تنط فوقها)، عملات بتلف، ودرع حماية بيحمي اللاعب 5 ثواني أو يمتص خبطة. كمان فيها صعوبة متدرجة، 3 أرواح مع مناعة مؤقتة، 4 حالات للعبة (`MENU`, `PLAYING`, `PAUSED`, `GAME_OVER`) بتشتغل بالكيبورد والماوس، ومؤثرات صوتية كبونص، مع Fallback shapes لو أي صورة أو صوت مش موجودين."

---

### ثانياً: أهم أسئلة الدكاترة والمعيدين والإجابات النموذجية

#### 1. إيه هو `clock.tick(60)` وإيه اللي يرجع منه (`dt_ms`)؟ وإيه يحصل لو شيلناه؟
- **الإجابة:** `clock.tick(60)` بيثبّت سرعة الحلقة الرئيسية على حد أقصى 60 فريم في الثانية (يعني كل فريم بياخد ~16.67ms) عشان اللعبة تشتغل بنفس السرعة على أي جهاز، وبيرجع `dt_ms` (Delta Time بالمللي ثانية) اللي بنستخدمه في المؤقتات زي `obstacle_timer`, `shield_timer`, `invincible_timer`.
- **لو شيلناه:** الحلقة هتشتغل بأقصى سرعة للمعالج (آلاف الفريمات في الثانية)، فاللعبة هتبقى سريعة جدًا ومش قابلة للعب وهتستهلك 100% من الـ CPU.

#### 2. إيه الفرق بين `pygame.display.flip()` و `pygame.display.update()`؟
- **الإجابة:** `flip()` بيحدّث الشاشة كلها مرة واحدة (عن طريق تبديل الـ Back Buffer بالـ Front Buffer — مبدأ الـ **Double Buffering** لمنع الرعشة Flickering). أما `update(rect_list)` يقدر يحدّث أجزاء محددة بس من الشاشة. وبما إن الخلفية والقضبان عندنا بتتحرك كلها كل فريم، فـ `flip()` هو الأنسب.

#### 3. إزاي عملتوا إحساس القفز في لعبة 2D Top-Down من غير جاذبية حقيقية؟
- **الإجابة:** استخدمنا **3 خدع بصرية مع بعض** في [player.py](file:///d:/ACU/CG/SubWay_Project/player.py#L76-L141):
  1. **التكبير والتصغير بدالة الـ Sine**: `jump_scale = 1.0 + 0.35 * math.sin(progress * math.pi)` — اللاعب بيكبر بسلاسة كأنه بيقرب من الكاميرا في قمة القفزة ويرجع لحجمه الطبيعي عند الهبوط.
  2. **ثبات الظل على الأرض**: الظل بيترسم عند `self.y` الثابتة بينما جسم اللاعب بيطلع لفوق شوية بـ `jump_offset_y`.
  3. **إيقاف حركة الأقدام**: الأقدام المتحركة بتقف وقت القفز (`if not self.is_jumping`).

#### 4. إزاي بتضمنوا إن اللاعب عمره ما يتحبس بين 3 عوائق في نفس اللحظة؟
- **الإجابة:** في دالة `spawn_obstacles()` في [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L207-L228)، بنعمل `random.shuffle([0, 1, 2])` وبنحدد أقصى عدد عوائق بـ `count = 2` (لما السرعة تعدي `6.5`) أو `1` في البداية. وبكده **دايمًا** الحارة الثالثة في القائمة المخلوطة بتفضل فاضية 100%.

#### 5. إزاي عملتوا حركة القضبان اللانهائية من غير ما نرسم مليون فلنكة؟
- **الإجابة:** في [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L263) بنحسب `self.track_offset = (self.track_offset + self.scroll_speed) % 50`. لأن المسافة بين كل فلنكة خشبية والتانية `50` بكسل، فكل ما الإزاحة توصل `50` بترجع لـ `0` بفضل عملية باقي القسمة (**Modulo**)، فيبان كأن القضبان بتتحرك بشكل لا نهائي بأقل عدد عمليات رسم.

#### 6. ليه في `get_rect()` بتاعة اللاعب والعائق صغّرتوا الـ Hitbox (`margin_x`, `margin_y`)، لكن في العملة لأ؟
- **الإجابة:** ده مبدأ معروف في تصميم الألعاب اسمه **Forgiving Hitboxes (Fair Collision Detection)**:
  - في العوائق واللاعب: صور الـ PNG فيها حواف شفافة، فلو استخدمنا الحجم الكامل اللاعب هيحس إنه خبط في الهواء! تصغير الـ Hitbox (بـ `10px` للاعب و `6px` للعائق) بيخلي اللعب عادل.
  - في العملات والـ PowerUps: بنسيب الـ Hitbox بالحجم الكامل عشان يكون جمعها مريح وسهل للاعب.

#### 7. ليه في `update()` و `check_collisions()` عملتوا قائمة جديدة (`active_obstacles = []`) بدل `self.obstacles.remove(obs)` جوا الـ `for` loop؟
- **الإجابة:** سؤال بايثون ذكي جدًا! حذف عناصر من قائمة أثناء عمل `for` loop عليها مباشرة بيسبب **Skipping elements** (تخطي العنصر اللي بعده لأن الـ indexes بتتشفت). بناء قائمة جديدة بالعناصر الباقية (`active_obstacles`) ثم استبدال القائمة القديمة آمن، أنضف، وأداؤه $O(n)$ بدل $O(n^2)$.

#### 8. إيه الفرق بين `KEYDOWN` و `pygame.key.get_pressed()`؟ وليه استخدمتوا `KEYDOWN`؟
- **الإجابة:** `KEYDOWN` بيشتغل **مرة واحدة فقط** لحظة ضغط الزرار، أما `get_pressed()` فبيرجع `True` في كل فريم طول ما إيدك على الزرار. في لعبتنا التنقل بين الحارات (3 حارات بس) والقفز والـ Pause لازم يحصلوا **مرة واحدة لكل ضغطة** مش 60 مرة في الثانية، لذلك `KEYDOWN` هو الاختيار الصح.

#### 9. ليه استخدمتوا `convert_alpha()` عند تحميل الصور، و `pygame.SRCALPHA` في القوائم؟
- **الإجابة:**
  - `convert_alpha()` بيحول تنسيق بكسلات الصورة لنفس تنسيق الشاشة مع الحفاظ على قناة الشفافية (**Alpha Channel**)، وده بيسرّع `screen.blit()` بشكل كبير.
  - `pygame.SRCALPHA` بيسمح لنا نعمل Surface شبه شفاف (RGBA) بدرجة شفافية زي `200/255` عشان لما نفتح `PAUSED` أو `MENU` نفضل شايفين خلفية القضبان وراها بشكل شيك.

#### 10. إيه اللي يحصل لو مسحنا مجلد `assets` كله وشغلنا اللعبة؟
- **الإجابة:** اللعبة **مش هتعمل Crash وهتفضل شغالة 100%**! لأننا عاملين **Graceful Degradation (Fallback)**:
  - `load_image()` بيرجع `None` لو الصورة مش موجودة، وكل كلاس (`Player`, `Obstacle`, `Coin`, `PowerUp`, `draw_tracks`) فيه بلوك `else:` بيرسم أشكال بديلة باستخدام `pygame.draw`.
  - `load_sound()` و `pygame.mixer.init()` جوا `try/except`، فلو الأصوات اتمسحت أو مفيش كارت صوت اللعبة بتشتغل عادي بدون صوت.

#### 11. إزاي حسبتوا ترتيب الرسم في `draw()`؟ وليه اللاعب بيترسم بعد العوائق؟
- **الإجابة:** طبقنا **Painter's Algorithm (خوارزمية الرسام)**: اللي بيترسم الأول بيكون في الخلفية واللي بيترسم الآخر بيكون فوق الكل. لذلك رسمنا بالترتيب: الخلفية والقضبان → العملات → الدروع → العوائق → **اللاعب** → الـ HUD والشاشات. رسم اللاعب بعد العوائق مهم عشان لما ينط فوق حاجز يظهر فوقه مش تحته!

#### 12. ليه في سطر 440 في `game.py` كتبتوا `(self.player.shield_timer + 999) // 1000`؟
- **الإجابة:** دي معادلة **Ceiling Division** (القسمة بالتقريب لأعلى) للأعداد الصحيحة: لما يتبقى `4500ms` بتدي `5s`، ولما يتبقى `200ms` بتدي `1s` بدل ما تظهر `0s` والدرع لسه شغال!

---

### ثالثاً: أسئلة التعديل المباشر أثناء المناقشة (Live Coding Questions)

لو الدكتور قالك: **"طب افتح الكود وعدلّي كذا دلوقتي وريني هتعملها إزاي؟"** — دي أشهر 8 تعديلات ممكن تتطلب منك بالسطر الدقيق:

| لو الدكتور طلب... | التعديل الدقيق (الملف والسطر) |
| :--- | :--- |
| **1. خلي الأرواح 5 بدل 3** | [settings.py](file:///d:/ACU/CG/SubWay_Project/settings.py#L45): عدل `MAX_LIVES = 5`. |
| **2. خلي العملة تدي 25 نقطة بدل 10** | [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L326): عدل `self.score = self.score + 25`. |
| **3. خلي الدرع يقعد 10 ثواني بدل 5** | [settings.py](file:///d:/ACU/CG/SubWay_Project/settings.py#L64): عدل `SHIELD_DURATION_MS = 10000`. |
| **4. خلّي القطار أسرع أو أبطأ** | [obstacle.py](file:///d:/ACU/CG/SubWay_Project/obstacle.py#L23): عدل `self.extra_speed = 2.0` للرقم المطلوب. |
| **5. خلّي اللاعب مايقدرش ينط فوق الحاجز (أو يقدر ينط فوق القطار)** | [obstacle.py](file:///d:/ACU/CG/SubWay_Project/obstacle.py#L24-L29): عدل `self.can_jump_over = True` أو `False`. |
| **6. ضيف حارة رابعة (4 Lanes)** | [settings.py](file:///d:/ACU/CG/SubWay_Project/settings.py#L18): عدل `LANE_CENTERS` لإضافة X رابع (مثلاً `[200, 333, 466, 600]`)، وفي [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L212) عدل `available_lanes = list(range(len(settings.LANE_CENTERS)))` وفي [L232](file:///d:/ACU/CG/SubWay_Project/game.py#L232) و [L246](file:///d:/ACU/CG/SubWay_Project/game.py#L246) عدل `randint(0, len(settings.LANE_CENTERS) - 1)`. |
| **7. احفظ الـ High Score في ملف عشان مايتمسحش لما نقفل اللعبة** | في `Game.__init__` نقرأه من ملف `highscore.txt` داخل `try/except FileNotFoundError`، ولما يتحدث في [game.py](file:///d:/ACU/CG/SubWay_Project/game.py#L370-L371) نكتبه بالـ `with open("highscore.txt", "w") as f: f.write(str(self.high_score))`. |
| **8. ضيف زرار Mute (`M`) للصوت أثناء اللعب** | نضيف `self.muted = False` في `Game.__init__`، وفي `play_sound()` نضيف شرط `if self.muted: return`، وفي `handle_key_down` داخل `"PLAYING"` نخلي زرار (مثلاً `K_m`) يبدّل `self.muted = not self.muted`. |

---

### رابعاً: نقاط تحسين مستقبلية (لو الدكتور سأل: "إيه اللي ممكن تطوّروه في اللعبة؟")

> [!NOTE]
> لما الدكتور يسألك "إيه عيوب الكود أو إيه اللي ممكن تحسّنه؟"، إنك ترد بوعي هندسي بيديك درجات كاملة في المناقشة:

1. **حفظ الـ `high_score` بشكل دائم (Persistence)**: حاليًا `high_score` بيتحفظ في الذاكرة طول ما اللعبة مفتوحة، لكن بيتمسح لما تقفل البرنامج؛ ممكن نحفظه في ملف JSON أو TXT.
2. **ربط الحركة والسرعة بـ `dt_ms` (Frame-Rate Independence)**: حاليًا المؤقتات مربوطة بـ `dt_ms`، لكن حركة `scroll_speed` و `jump_frame` مربوطة بعدد الفريمات (مظبوطة على 60 FPS)؛ لو الجهاز أبطأ ممكن نضرب السرعة في `dt_ms / 16.67` عشان السرعة تفضل ثابتة حتى لو الـ FPS نزل.
3. **عدم إنشاء `overlay = pygame.Surface(...)` كل فريم**: في `draw_menu`, `draw_pause`, `draw_game_over` بننشئ Surface شفاف جديد كل فريم؛ الأفضل للأداء ننشئه مرة واحدة في `__init__` ونعيد استخدامه.
4. **موسيقى خلفية (Background Music) + زرار Mute**: إضافة `pygame.mixer.music` مع إمكانية كتم الصوت.
5. **أنواع Power-Ups إضافية**: مثل **مغناطيس عملات (Coin Magnet)** أو **مضاعف سكور (2x Score)**.
