# source/components/furniture.py
import pygame
from source.constants import COLORS

class Furniture:
    def __init__(self, x, y, w, h, type="trash"):
        self.rect = pygame.Rect(x, y, w, h)
        self.type = type

    def draw(self, screen):
        if self.type == "trash":
            pygame.draw.rect(screen, COLORS["STORAGE_BOX"], self.rect)
            pygame.draw.rect(screen, COLORS["BORDER"], self.rect, 2)
            font = pygame.font.SysFont("SimHei", 16)
            screen.blit(font.render("垃圾桶", True, COLORS["TEXT"]), (self.rect.x+5, self.rect.y+5))
        elif self.type == "restock":
            pygame.draw.rect(screen, COLORS["STORAGE_BOX"], self.rect)
            pygame.draw.rect(screen, COLORS["BORDER"], self.rect, 2)
            font = pygame.font.SysFont("SimHei", 16)
            screen.blit(font.render("补货货架", True, COLORS["TEXT"]), (self.rect.x+5, self.rect.y+5))