
"""Central configuration for Cell Architect."""

# Board dimensions
ROWS = 24
COLS = 40
CELL_SIZE = 20

BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE

# # Original game's colour palette

# COLORS = {
#     "background": "#24305d",
#     "empty": "#111A2E",
#     "grid": "#263653",
#     "build": "#1E293B",
#     "target": "#70568A",
#     "wall": "#F59E0B",
#     "gold": "#FBBF24",
#     "pink": "#63376A",
#     "warning": "#c9c6d9",
#     "good": "#f7f4ff",
#     "muted": "#A6A0BD",
#     "button": "#25203D",
#     "button_hover": "#382B58",
#     "button_border": "#514273",
#     "accent": "#A78BFA",
#     "blue": "#60A5FA",
# }

# AGE_COLORS = [
#     "#B8F7D4",
#     "#63E6BE",
#     "#38BDF8",
#     "#818CF8",
#     "#f1edf7",
# ]
#Earthy 
COLORS = {
    "background": "#14251D",
    "empty": "#1B3027",
    "grid": "#345044",
    "build": "#284638",
    "target": "#20382D",
    "wall": "#D98B4A",
    "gold": "#E8C77B",
    "pink": "#C98572",
    "warning": "#E7B78A",
    "good": "#E8E3C8",

    # HUD and button colours
    "muted": "#A7B8A5",
    "button": "#294335",
    "button_hover": "#3B5B45",
    "button_border": "#54715D",
    "accent": "#A8C686",
    "blue": "#83B8C4",
}

# Cell colours based on age
AGE_COLORS = [
    "#D5E8B5",
    "#A8C686",
    "#83B8C4",
    "#D4B77A",
    "#C98572",
]



# Simulation defaults
DEFAULT_FPS = 10
MIN_FPS = 1
MAX_FPS = 30

# Game information
GAME_TITLE = "Cell Architect"
TOTAL_CAMPAIGN_LEVELS = 10

# Window and interface
HUD_HEIGHT = 122
RENDER_FPS = 60

# Simulation Speed -generation per sec
DEFAULT_FPS = 5
MIN_FPS = 1
MAX_FPS = 30
