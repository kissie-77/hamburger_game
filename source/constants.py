import pygame

# ==================== 颜色定义 ====================
COLORS = {
    "WALL": (240, 235, 225),
    "COUNTER_TOP": (220, 215, 205),
    "COUNTER_SIDE": (200, 195, 185),
    "WINDOW_FRAME": (100, 90, 80),
    "WINDOW_GLASS": (200, 220, 230),
    "FLOOR": (180, 170, 160),
    "ASSEMBLE_TABLE": (230, 225, 215),
    "CUT_BOARD": (180, 130, 80),
    "CUT_BOARD_SHADOW": (160, 110, 60),
    "GRILL": (120, 110, 100),
    "GRILL_GRID": (80, 70, 60),
    "STORAGE_BOX": (210, 200, 190),
    "STORAGE_BOX_SHADOW": (190, 180, 170),
    "TOMATO": (255, 80, 80),
    "LETTUCE": (80, 180, 80),
    "CHEESE": (255, 200, 80),
    "PATTY": (130, 80, 50),
    "FISH": (200, 220, 230),
    "EGG": (255, 240, 100),
    "ONION": (180, 120, 200),
    "CUCUMBER": (100, 200, 100),
    "KETCHUP": (220, 50, 50),
    "MUSTARD": (200, 200, 50),
    "MAYONNAISE": (255, 250, 240),
    "KNIFE": (150, 150, 150),
    "KNIFE_HANDLE": (100, 50, 30),
    "SELECTED": (0, 200, 0),
    "TEXT": (50, 40, 30),
    "MONEY": (0, 100, 0),
    "TIMER": (200, 50, 50),
    "BORDER": (80, 70, 60),
    "WHITE": (255, 255, 255),
    "YELLOW": (255, 255, 0),
    "RED": (255, 0, 0),
    "GREEN": (0, 255, 0),
    "BLACK": (0, 0, 0)
}

# ==================== 设计分辨率（游戏原始设计尺寸）====================
BASE_SCREEN_W = 800
BASE_SCREEN_H = 600

# ==================== 运行时窗口尺寸 ====================
SCREEN_W = 800
SCREEN_H = 600
SCREEN_SIZE = (SCREEN_W, SCREEN_H)

# ==================== 缩放系数 ====================
SCALE_X = 1.0
SCALE_Y = 1.0
SCALE = 1.0

# ==================== 黑框偏移量 ====================
DRAW_OFFSET_X = 0
DRAW_OFFSET_Y = 0

# ==================== 其他设置 ====================
BG_MULTI = 1.0
PLAYER_MULTI = 1.0
FPS = 60

# ==================== 更新缩放系数 ====================
def update_scale(new_width, new_height):
    global SCREEN_W, SCREEN_H, SCREEN_SIZE, SCALE_X, SCALE_Y, SCALE
    SCREEN_W = new_width
    SCREEN_H = new_height
    SCREEN_SIZE = (SCREEN_W, SCREEN_H)
    # 计算等比缩放
    scale_x = SCREEN_W / BASE_SCREEN_W
    scale_y = SCREEN_H / BASE_SCREEN_H
    SCALE = min(scale_x, scale_y)
    SCALE_X = SCALE
    SCALE_Y = SCALE