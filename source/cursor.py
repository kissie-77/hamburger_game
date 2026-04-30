import pygame
from . import setup
from . import constants as C

class Cursor:
    def __init__(self):
        self.img_base = setup.GRAPHICS['item_objects']
        self.img = self.img_base
        self.update_size()  # 初始化尺寸
        pygame.mouse.set_visible(False)

    def update_size(self):
        # 缩放光标尺寸
        scale = min(C.SCALE_X, C.SCALE_Y)
        cursor_size = (int(24 * scale), int(24 * scale))
        self.img = pygame.transform.scale(self.img_base, cursor_size)
        self.img = self.img.convert_alpha()

    def update(self, screen):
        # 每次更新都检查缩放
        self.update_size()
        mx, my = pygame.mouse.get_pos()
        # 居中显示光标
        draw_x = mx - self.img.get_width() // 2
        draw_y = my - self.img.get_height() // 2
        screen.blit(self.img, (draw_x, draw_y))