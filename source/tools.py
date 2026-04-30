import pygame
from . import setup
from .sound import sound
from . import constants as C

class Game:
    def __init__(self):
        self.screen = setup.SCREEN
        self.clock = pygame.time.Clock()
        self.keys = None

    def run(self, state):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return
                
                # ========== 注释掉或删除整个 VIDEORESIZE 事件 ==========
                # if event.type == pygame.VIDEORESIZE:
                #     setup.SCREEN = pygame.display.set_mode(
                #         (event.w, event.h), pygame.RESIZABLE
                #     )
                #     self.screen = setup.SCREEN
                #     C.update_scale(event.w, event.h)

                if event.type == pygame.KEYDOWN:
                    self.keys = pygame.key.get_pressed()
                if event.type == pygame.KEYUP:
                    self.keys = pygame.key.get_pressed()

                state = state.handle_event(event)

            sound.auto_play_for_state(state.__class__.__name__)

            self.screen.fill((0, 0, 0))
            state = state.update(self.screen)
            pygame.display.update()
            self.clock.tick(C.FPS)