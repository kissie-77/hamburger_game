# source/components/counter.py
import pygame
from source.constants import COLORS

class Counter:
    def __init__(self, x, y, w, h, name=""):
        self.rect = pygame.Rect(x, y, w, h)
        self.name = name

    def draw_3d_counter(self, screen):
        pygame.draw.rect(screen, COLORS["COUNTER_TOP"], self.rect)
        pygame.draw.rect(screen, COLORS["COUNTER_SIDE"], (self.rect.x, self.rect.y+self.rect.h, self.rect.w, int(self.rect.h*0.05)))
        pygame.draw.rect(screen, COLORS["BORDER"], (self.rect.x, self.rect.y, self.rect.w, self.rect.h+int(self.rect.h*0.05)), 2)
        if self.name:
            font = pygame.font.SysFont("SimHei", 20)
            screen.blit(font.render(self.name, True, COLORS["TEXT"]), (self.rect.x+self.rect.w//3, self.rect.y+self.rect.h//2))

    def draw_3d_box(self, screen, box_rect, name=""):
        pygame.draw.rect(screen, COLORS["STORAGE_BOX"], box_rect)
        pygame.draw.rect(screen, COLORS["STORAGE_BOX_SHADOW"], (box_rect.x+5, box_rect.y+5, box_rect.w-10, box_rect.h-10))
        pygame.draw.rect(screen, COLORS["BORDER"], box_rect, 2)
        if name:
            font = pygame.font.SysFont("SimHei", 16)
            screen.blit(font.render(name, True, COLORS["TEXT"]), (box_rect.x+box_rect.w//4, box_rect.y+box_rect.h//2))

    def draw_3d_plate(self, screen, plate_rect):
        pygame.draw.ellipse(screen, COLORS["STORAGE_BOX_SHADOW"], plate_rect)
        pygame.draw.ellipse(screen, (255,255,255), (plate_rect.x+5, plate_rect.y+5, plate_rect.w-10, plate_rect.h-10))
        pygame.draw.ellipse(screen, COLORS["BORDER"], plate_rect, 2)

    def draw(self, screen):
        self.draw_3d_counter(screen)