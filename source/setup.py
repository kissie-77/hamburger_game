import pygame
import os
from . import constants as C

pygame.init()

# ========== 改为固定窗口，不可缩放！ ==========
SCREEN = pygame.display.set_mode(
    (C.BASE_SCREEN_W, C.BASE_SCREEN_H),  # 固定800x600
    # pygame.RESIZABLE  # 删除这行！
)

# ------------------------------
# 加载图片
# ------------------------------
def load_graphics(path, accept=('.png', '.jpg', '.bmp', '.gif')):
    graphics = {}
    for pic in os.listdir(path):
        name, ext = os.path.splitext(pic)
        if ext.lower() in accept:
            img_path = os.path.join(path, pic)
            img = pygame.image.load(img_path)
            if img.get_alpha():
                img = img.convert_alpha()
            else:
                img = img.convert()
            graphics[name] = img
    return graphics

# ------------------------------
# 加载音效
# ------------------------------
def load_sounds(path, accept=('.wav', '.mp3', '.ogg')):
    sounds = {}
    for s in os.listdir(path):
        name, ext = os.path.splitext(s)
        if ext.lower() in accept:
            sound_path = os.path.join(path, s)
            sounds[name] = pygame.mixer.Sound(sound_path)
    return sounds

GRAPHICS = load_graphics('resources/graphics')
SOUNDS = load_sounds('resources/music')
SOUNDS['订单正确'] = pygame.mixer.Sound(os.path.join("resources/music", "订单正确.wav"))
SOUNDS['煎肉'] = pygame.mixer.Sound(os.path.join("resources/music", "煎肉.wav"))
SOUNDS['组装'] = pygame.mixer.Sound(os.path.join("resources/music", "组装.mp3"))