"""Зелёные стили v2: настоящие обои из зелёных райсов, окна и панель окрашены в зелень."""
from green import pal, g

JBM = "JetBrains+Mono:wght@400;700"
SH = "0 12px 32px rgba(0,0,0,.45)"

INTRO = ("13 зелёных стилей для Ambxst и 1 стиль на другой оболочке — Bioma. Обои взяты из популярных зелёных райсов и коллекций (Everforest-обои, dharmx/walls, зелёные темы omarchy, обои Bioma). "
         "Что изменилось: зелень теперь не только на обоях — окна, терминал и панель сами окрашены в зелёный и полупрозрачны (размытие niri под окнами), значки рабочих столов меняются под тему: листья, стебли бамбука, клетки. "
         "Ряд 1–4 — абстрактная зелень, 5–9 — конкретный лес и вода, 10–13 — город, техника и свет. Bioma — две доски: пустой стол с «организмами» и рабочий стол.")


def s_(id_, name, note, palette, **kw):
    return g(id_, name, note, palette, **kw)


STYLES = [
    s_("monstera", "Монстера",
       "Тема: абстрактные джунгли — тёмные листья монстеры крупным планом.\nЗелень: окна из тёмно-изумрудного стекла с сильным размытием, сквозь них проступают листья; активное окно светится изумрудом. Рабочие столы — листья: активный залит.\nФорма: бара нет, только островок сверху — листья не перекрыты полосой.\nAmbxst: ✓ notch, ✓ blur окон в niri, ~ листья вместо цифр — правка QML.",
       pal("#07130e", "#0b1d15e8", "#10281d", "#e2f3e8", "#8fbca3", "#3ddc97", "#c6f36b", "#04170e", "#1e4a37", win="#0a1a12b3"),
       img="monstera", bar="notch", bar_h=38, notch_w=460, ws="leaf", blur=26, r_small=12, ws_radius=12, r_panel=18, r_win=16, gap=14,
       panel_bw=1, win_bw=1, ring=0, active_shadow="0 0 0 1.5px #3ddc97, 0 0 32px rgba(61,220,151,.28)", term_bg="#06120cc4"),
    s_("leaves", "Листва",
       "Тема: сочная листва на солнце — самый яркий зелёный набор.\nЗелень: пухлые таблетки панели цвета молодого листа, окна густо-зелёные полупрозрачные, акцент — салатовый с жёлтым.\nФорма: круглые таблетки, скругления 22 px, округлый шрифт Comfortaa — мягко, как листья.\nAmbxst: ✓ roundness 24, pillStyle, ✓ blur в niri.",
       pal("#0d2012", "#173a1fe6", "#1f4a28", "#f0fae6", "#b6d6a6", "#8ee35e", "#f4d35e", "#0d2012", "#2f5e36", win="#0f2615cc"),
       img="leaves", bar="pills", bar_h=40, bar_margin=8, ws="leaf", blur=18, r_small=99, ws_radius=99, r_panel=99, r_win=22, gap=14,
       panel_bw=0, win_bw=0, ring=3, win_shadow=SH, fonts=["Comfortaa:wght@500;700", JBM], ui_font="Comfortaa, sans-serif"),
    s_("cells", "Клетки",
       "Тема: зелень под микроскопом — клетки листа с хлоропластами.\nЗелень: лаймовые «хлоропласты» в акцентах, окна из полупрозрачной тёмной ткани, рабочие столы — клетки с ядром.\nФорма: у панели нет подложки — значки плавают прямо над обоями, окна с большим скруглением 26 px, как оболочки клеток.\nAmbxst: ✓ прозрачный бар (srBarBg 0), ~ клетки вместо цифр — правка QML.",
       pal("#0b100b", "#121a12cc", "#182318", "#e6f0dc", "#a3b896", "#c8e86a", "#46c2a8", "#141c05", "#2b3d27", win="#0d140dc2"),
       img="cells", bar="nobg", bar_h=40, ws="cells", blur=20, r_small=14, ws_radius=14, r_panel=22, r_win=26, gap=16,
       panel_bw=1, win_bw=1, ring=0, active_shadow="0 0 0 1.5px #c8e86a"),
    s_("dragon", "Нефритовый дракон",
       "Тема: резной нефритовый дракон в неоне — драгоценная, светящаяся зелень.\nЗелень: рамки окон — градиент от нефрита к бирюзе, свечение, капсула панели светится по краю.\nФорма: одна капсула по центру, как украшение; окна со средним скруглением.\nAmbxst: ✓ капсула (бар по центру), ✓ градиентная рамка niri (active-gradient), ✓ blur.",
       pal("#04100c", "#071a14e6", "#0b241b", "#dcf7ec", "#86c4ad", "#3ef0a0", "#39d0d8", "#02160d", "#1a4a3a", win="#06150fcc"),
       img="dragon", bar="capsule", bar_h=40, bar_margin=8, ws="dots", blur=16, r_small=12, ws_radius=12, r_panel=99, r_win=14, gap=12,
       panel_bw=1, win_bw=2, ring=0, win_gradient="linear-gradient(135deg,#3ef0a0,#39d0d8 60%,#1a7a64)",
       active_shadow="0 0 30px rgba(62,240,160,.3)", panel_shadow="0 0 22px rgba(62,240,160,.25)"),
    s_("lake", "Озёрный лес",
       "Тема: живой хвойный лес над озером, туман на вершинах — классика Everforest.\nЗелень: палитра Everforest, но насыщеннее; окна — зелёное стекло, видно отражение леса.\nФорма: парящая полоса с отступом — оставляет небо и туман над лесом.\nAmbxst: ✓ всё конфигом; matugen с картинки даёт близкий зелёный.",
       pal("#121c15", "#16241bd9", "#1d2f23", "#e3ead7", "#a6b89a", "#a7c080", "#dbbc7f", "#16200f", "#2f4434", win="#142019cc"),
       img="lake", bar="float", bar_h=36, bar_margin=10, ws="dots", blur=18, r_small=10, ws_radius=10, r_panel=14, r_win=12, gap=12,
       panel_bw=1, win_bw=2, ring=0, win_shadow=SH, panel_shadow=SH),
    s_("path", "Лесная тропа",
       "Тема: деревянная лестница в сыром лесу, папоротник, туман.\nЗелень: Everforest Dark Hard — тёмный мох с оранжевым акцентом (цвет дерева ступеней).\nФорма: «рамка экрана» — лес обступает окна со всех сторон, сверху кромка-бар.\nAmbxst: ✓ frameEnabled + containBar; matugen — с заданным зелёным цветом (обои дают серо-синий).",
       pal("#151c17", "#18211b", "#202b23", "#d9e0cc", "#9aab92", "#a7c080", "#e69875", "#151c17", "#2c3a30", win="#161e19e6"),
       img="path", bar="frame", bar_h=40, frame_t=10, frame_r=16, ws="num", blur=12, r_small=8, ws_radius=8, r_panel=12, r_win=10, gap=10,
       win_bw=0, ring=2),
    s_("swamp", "Болото",
       "Тема: затопленный лес — мёртвые стволы, тёмная вода, ряска.\nЗелень: мутная оливково-бирюзовая вода в окнах, акцент — ряска.\nФорма: «кочки» — у бара нет подложки, три отдельных островка, между ними вода.\nAmbxst: ✓ бар без подложки, roundness 16; matugen — с заданным зелёным.",
       pal("#0f1712", "#16221be6", "#1d2c23", "#e0e8dc", "#9fb3a5", "#a9c04a", "#6fb3a6", "#121a06", "#2c4034", win="#111b15cc"),
       img="swamp", bar="blocks", bar_h=40, bar_margin=8, ws="dots", blur=14, r_small=14, ws_radius=14, r_panel=18, r_win=16, gap=16,
       panel_bw=1, win_bw=0, ring=2, win_shadow=SH),
    s_("bamboo", "Бамбуковая роща",
       "Тема: ночная бамбуковая роща — вертикальные стебли, тишина.\nЗелень: бледно-бамбуковый акцент на почти чёрном зелёном, тонкие линии.\nФорма: тонкая полоса во всю ширину; рабочие столы — стебли бамбука, активный выше. Окна почти без скругления, тонкая рамка — строго, вертикально.\nAmbxst: ✓ полоса, ~ стебли вместо цифр — правка QML.",
       pal("#0a110e", "#0c1511e6", "#121e18", "#dde8de", "#8fa898", "#9fd3a8", "#d8c38a", "#0a110e", "#22352b", win="#0b1310d9"),
       img="bamboo", bar="full", bar_h=34, ws="bamboo", blur=10, r_small=4, ws_radius=4, r_panel=0, r_win=4, gap=14,
       panel_bw=1, win_bw=1, ring=0, fonts=["Manrope:wght@400;500;600;700", JBM], ui_font="Manrope, sans-serif", clock_ls=".08em"),
    s_("ink", "Тушь и нефрит",
       "Тема: китайская живопись тушью — горы в тумане, сосны, кони.\nЗелень: бледный нефрит вместо белого, тёмно-нефритовые акценты, красный оттенок печати.\nФорма: светлая полоса во всю ширину с тонкой линией тушью; окна как листы бумаги — тонкая тёмная рамка, почти без скругления, шрифт с засечками.\nAmbxst: ✓ светлая тема (matugen light), ✓ полоса.",
       pal("#eef3ec", "#e6ede3e6", "#dfe8dc", "#1c2a21", "#556b5c", "#3f6b52", "#b0413e", "#f3f7f1", "#9fb2a3", win="#f2f6efeb", light=True),
       img="ink", bar="full", bar_h=34, ws="num", blur=12, r_small=2, ws_radius=2, r_panel=0, r_win=3, gap=14,
       panel_bw=1, win_bw=1, ring=0, win_inactive="#9fb2a3", win_active="#1c2a21", term_bg="#e8efe5f0",
       fonts=["Noto+Serif:wght@400;600;700", JBM], ui_font="'Noto Serif', serif", bevel_lo="#cfd9cc"),
    s_("cartoon", "Мультяшные джунгли",
       "Тема: нарисованные джунгли — плоская яркая зелень, как в мультфильме.\nЗелень: самый «громкий» зелёный: салатовые панели, тёмно-зелёные толстые контуры, жёсткие тени без размытия.\nФорма: отдельные блоки с обводкой 3 px и сдвинутой тенью — как вырезанные из бумаги; шрифт Nunito.\nAmbxst: ✓ блоки, ✓ обводка; жёсткая тень окон — niri shadow softness 0.",
       pal("#e8f8d2", "#f1fbdc", "#dcf3bb", "#0f3414", "#3d6b3f", "#2fb344", "#ffcf3f", "#f6ffe8", "#0f3414", win="#f4fce6", light=True),
       img="cartoon", bar="blocks", bar_h=40, bar_margin=8, ws="leaf", r_small=12, ws_radius=12, r_panel=14, r_win=14, gap=16,
       panel_bw=3, panel_border="#0f3414", win_bw=3, win_active="#0f3414", win_inactive="#0f3414", ring=0,
       win_shadow="6px 6px 0 #0f3414", panel_shadow="4px 4px 0 #0f3414", term_bg="#123d18", term_fg="#f1fbdc", term_muted="#9fd39a",
       fonts=["Nunito:wght@500;700;800", JBM], ui_font="Nunito, sans-serif", clock_weight=800),
    s_("street", "Зелёный нуар",
       "Тема: ночной город под дождём, зелёные фонари отражаются в асфальте.\nЗелень: жёлто-зелёный свет фонарей как акцент, всё остальное — тёмное зелёное стекло; красный — стоп-сигналы.\nФорма: узкая чёрная полоса, острые углы, плотные зазоры 6 px — по-городскому.\nAmbxst: ✓ всё конфигом; matugen с картинки даёт оливковый, близко.",
       pal("#090d09", "#0a0e0ae8", "#121a12", "#e2e8d6", "#9aa88e", "#d4f06b", "#e86a5a", "#131a03", "#26331f", win="#0b110bd9"),
       img="street", bar="full", bar_h=30, ws="num", blur=10, r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=6,
       panel_bw=1, win_bw=1, ring=0, fonts=["Roboto+Condensed:wght@400;500;700", JBM], ui_font="'Roboto Condensed', sans-serif"),
    s_("phosphor", "Фосфор",
       "Тема: зелёный люминофор старого монитора, падающие светящиеся точки.\nЗелень: чистый #39ff14 на чёрном, всё моноширинное.\nФорма: текстовая полоса в духе TUI — скобки вместо кнопок, без иконок; окна прямоугольные с тонкой зелёной рамкой.\nAmbxst: ✓ шрифты и цвета, ~ текстовые модули — правка QML.",
       pal("#000000", "#020802", "#061206", "#b8ffb0", "#4fae45", "#39ff14", "#c8ff5a", "#000000", "#145c0e", win="#000000e0"),
       img="phosphor", bar="tui", bar_h=30, ws="bracket", r_small=0, ws_radius=0, r_panel=0, r_win=0, gap=8,
       panel_bw=1, win_bw=1, ring=0, ui_font="'JetBrains Mono', monospace", active_shadow="0 0 18px rgba(57,255,20,.22)"),
    s_("lofi", "Зелёное лето",
       "Тема: лоу-фай рисунок — солнечная комната, растения, мятные шторы.\nЗелень: светлая мятная тема, бирюзово-зелёный акцент и тёплый оранжевый.\nФорма: светлая парящая полоса, мягкие скругления 16 px, терминал тёмно-бирюзовый для контраста.\nAmbxst: ✓ светлая тема matugen, ✓ парящая полоса.",
       pal("#eaf6f1", "#f4fbf7e6", "#e2f1ea", "#13302a", "#4b6e64", "#13a386", "#f08a5d", "#f4fffb", "#b9d8cd", win="#f4fbf7e6", light=True),
       img="lofi", bar="float", bar_h=36, bar_margin=10, ws="dots", blur=14, r_small=12, ws_radius=12, r_panel=16, r_win=16, gap=14,
       panel_bw=0, win_bw=0, ring=2, win_shadow="0 10px 30px rgba(19,48,42,.25)", panel_shadow="0 8px 24px rgba(19,48,42,.2)",
       term_bg="#12302be8", term_fg="#e6f7f0", term_muted="#8fc4b5", fonts=["Nunito:wght@500;700;800", JBM], ui_font="Nunito, sans-serif"),
]

# Bioma: палитра по умолчанию из config/palettes/default.json и docs/design/tokens.css
BIOMA = dict(bg="#12160f", elev="#1d2418", cell="#252d1f", text="#eaf1e6", muted="rgba(234,241,230,.70)", faint="rgba(234,241,230,.54)",
             line="#4f643f", node="#6a8755", rim="#88a772", primary="#b9de6b", secondary="#3fbfa0",
             calm="#6ee7a6", active="#f2c14e", alert="#ff6b5d", glass="rgba(37,45,31,.72)", tissue="rgba(29,36,24,.5)")
