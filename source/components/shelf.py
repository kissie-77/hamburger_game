# source/components/shelf.py
import pygame
from source.constants import COLORS

class Shelf:
    def __init__(self, x, y, w, h):
        self.rect = pygame.Rect(x, y, w, h)

    def draw(self, screen):
        pygame.draw.rect(screen, COLORS["STORAGE_BOX"], self.rect)
        pygame.draw.rect(screen, COLORS["BORDER"], self.rect, 2)
        font = pygame.font.SysFont("SimHei", 20)
        screen.blit(font.render("食材置物架", True, COLORS["TEXT"]), (self.rect.x+5, self.rect.y-20))