import pygame
from .. import setup
from .. import constants as C

class Grill:
    def __init__(self):
        # 煎锅区域（只做碰撞，不画贴图）
        self.base_x = 85
        self.base_y = 425
        self.base_width = 155
        self.base_height = 65

        self.x = int(self.base_x * C.SCALE_X)
        self.y = int(self.base_y * C.SCALE_Y)
        self.width = int(self.base_width * C.SCALE_X)
        self.height = int(self.base_height * C.SCALE_Y)

        # 肉片贴图
        try:
            self.patty_image = setup.GRAPHICS['patty']
        except KeyError:
            self.patty_image = pygame.Surface((60, 20))
            self.patty_image.fill((100, 100, 100))

        self.has_patty = False
        self.patty_cooked = False
        self.cook_start_time = 0
        self.cook_duration = 4000

        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.font = pygame.font.SysFont(None, int(30 * C.SCALE_X))

    def update(self):
        self.x = int(self.base_x * C.SCALE_X)
        self.y = int(self.base_y * C.SCALE_Y)
        self.width = int(self.base_width * C.SCALE_X)
        self.height = int(self.base_height * C.SCALE_Y)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

        if self.has_patty and not self.patty_cooked:
            current_time = pygame.time.get_ticks()
            elapsed = current_time - self.cook_start_time
            if elapsed >= self.cook_duration:
                self.patty_cooked = True

    def draw(self, screen):
        # 不画煎锅，只画肉饼
        if self.has_patty:
            patty_x = self.x + self.width // 2 - int(30 * C.SCALE_X)
            patty_y = self.y + self.height // 2 - int(10 * C.SCALE_Y)

            scaled_patty = pygame.transform.scale(
                self.patty_image,
                (int(60 * C.SCALE_X), int(38 * C.SCALE_Y))
            )

            if not self.patty_cooked:
                scaled_patty = scaled_patty.copy()
                scaled_patty.fill((255,255,255,128), special_flags=pygame.BLEND_RGBA_MULT)

            screen.blit(scaled_patty, (patty_x, patty_y))

            if not self.patty_cooked:
                current_time = pygame.time.get_ticks()
                elapsed = current_time - self.cook_start_time
                remaining = max(0, self.cook_duration - elapsed) // 1000
                text_color = (255,255,255)
                time_text = self.font.render(f"{remaining}s", True, text_color)
                time_rect = time_text.get_rect(center=(self.x + self.width//2, patty_y - int(20 * C.SCALE_X)))
                screen.blit(time_text, time_rect)

    def add_patty(self):
        if not self.has_patty:
            self.has_patty = True
            self.patty_cooked = False
            self.cook_start_time = pygame.time.get_ticks()
            return True
        return False

    def remove_patty(self):
        if not self.has_patty:
            return None

        patty_state = {
            "name": "肉片",
            "cooked": self.patty_cooked,
            "failed": False,
            "overcooked": False
        }
        self.has_patty = False
        self.patty_cooked = False
        return patty_state

    def handle_click(self, mouse_pos):
        # 煎熟 → 点一下就拿走，返回肉的状态
        if self.rect.collidepoint(mouse_pos) and self.has_patty and self.patty_cooked:
            return self.remove_patty()
        return None