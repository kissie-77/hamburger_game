import pygame
from .. import setup
from .. import constants as C
from ..cursor import Cursor
from ..sound import sound
from ..components.info import InfoPanel
from ..components.ingredient import (
    get_clicked_ingredient,
    DraggableIngredient,
    INGREDIENT_MAP,
    STACK_INGREDIENT_MAP
)
from ..game_logic import GameLogic
from ..components.grill import Grill

class Level:
    def __init__(self, level_num=1, main_menu=None):
        self.bg = setup.GRAPHICS['level_bg']
        self.main_menu = main_menu
        self.logic = GameLogic(level_num)
        self.cursor = Cursor()
        self.ui = InfoPanel()

        self.dragging_ing = None
        self.dragging_burger = False
        self.burger_drag_pos = (0, 0)

        self.grill = Grill()
        self.cooked_patty = None

        sound.stop_bgm()
        sound.play_game_music()
        
        self.base_width = 800
        self.base_height = 600

        # 只定义垃圾桶区域，不加载任何图片
        self.trash_rect = pygame.Rect(725, 545, 75, 45)
        
        # 暂停功能
        self.paused = False
        self.pause_menu = None
        self.level_num = level_num
        self.pause_btn_font = pygame.font.SysFont('SimHei', 30)

    def update(self, screen):
        w, h = screen.get_size()
        
        scale_x = w / self.base_width
        scale_y = h / self.base_height
        scale = min(scale_x, scale_y)
        
        offset_x = (w - self.base_width * scale) // 2
        offset_y = (h - self.base_height * scale) // 2
        
        C.SCALE_X = scale
        C.SCALE_Y = scale
        C.SCALE = scale
        C.SCREEN_W = w
        C.SCREEN_H = h
        C.DRAW_OFFSET_X = offset_x
        C.DRAW_OFFSET_Y = offset_y
        
        screen.fill((0, 0, 0))
        
        bg_w, bg_h = self.bg.get_size()
        bg_scale_w = self.base_width / bg_w
        bg_scale_h = self.base_height / bg_h
        bg_scale = min(bg_scale_w, bg_scale_h)
        new_w = int(bg_w * bg_scale)
        new_h = int(bg_h * bg_scale)
        scaled_bg = pygame.transform.scale(self.bg, (new_w, new_h))
        bg_x = offset_x + (self.base_width * scale - new_w) // 2
        bg_y = offset_y + (self.base_height * scale - new_h) // 2
        screen.blit(scaled_bg, (bg_x, bg_y))
        
        self.grill.update()
        self.grill.draw(screen)
        
        self.logic.customer.draw(screen, self.logic.wait_time, self.logic.wait_max)
        
        self.ui.draw_order(screen, self.logic.order)
        
        y_offset = 0
        burger_size = (int(64 * scale), int(64 * scale))
        y_offset_step = int(10 * scale)
        
        if self.dragging_burger:
            for name in self.logic.stack:
                img_key = STACK_INGREDIENT_MAP[name]
                img = setup.GRAPHICS[img_key]
                img = pygame.transform.scale(img, burger_size)
                draw_x = int(self.burger_drag_pos[0] * scale - burger_size[0]//2 + offset_x)
                draw_y = int(self.burger_drag_pos[1] * scale - burger_size[1]//2 - y_offset + offset_y)
                screen.blit(img, (draw_x, draw_y))
                y_offset += y_offset_step
        else:
            base_x = int(390 * scale + offset_x)
            base_y = int(440 * scale + offset_y)
            for name in self.logic.stack:
                img_key = STACK_INGREDIENT_MAP[name]
                img = setup.GRAPHICS[img_key]
                img = pygame.transform.scale(img, burger_size)
                draw_x = base_x
                draw_y = base_y - y_offset
                screen.blit(img, (draw_x, draw_y))
                y_offset += y_offset_step
        
        if self.dragging_ing:
            drag_rect = self.dragging_ing.rect
            scaled_x = int(drag_rect.x * scale + offset_x)
            scaled_y = int(drag_rect.y * scale + offset_y)
            scaled_w = int(drag_rect.width * scale)
            scaled_h = int(drag_rect.height * scale)
            scaled_img = pygame.transform.scale(self.dragging_ing.image, (scaled_w, scaled_h))
            screen.blit(scaled_img, (scaled_x, scaled_y))
        
        self.logic.feedback = ""
        
        self.ui.draw_hud(
            screen,
            self.logic.level_num,
            self.logic.score,
            self.logic.wrong,
            self.logic.max_wrong,
            self.logic.time_left,
            self.logic.config["target_score"]
        )
        
        # 绘制暂停按钮
        pause_btn_size = int(50 * scale)
        pause_btn_x = int(720 * scale + offset_x)
        pause_btn_y = int(20 * scale + offset_y)
        pause_btn_rect = pygame.Rect(pause_btn_x, pause_btn_y, pause_btn_size, pause_btn_size)
        pygame.draw.rect(screen, (80, 80, 80), pause_btn_rect, border_radius=5)
        pygame.draw.rect(screen, (200, 200, 200), pause_btn_rect, 2, border_radius=5)
        pause_text = self.pause_btn_font.render("||", True, (255, 255, 255))
        pause_text_rect = pause_text.get_rect(center=pause_btn_rect.center)
        screen.blit(pause_text, pause_text_rect)
        
        self.cursor.update(screen)
        
        if self.paused:
            if self.pause_menu is None:
                from .pause import PauseMenu
                self.pause_menu = PauseMenu(self.main_menu, self.level_num)
            self.pause_menu.update(screen)
            return self
        
        self.logic.update_timers()

        if self.logic.is_win():
            sound.stop_bgm()
            if self.main_menu and self.logic.level_num < 3:
                self.main_menu.unlocked[self.logic.level_num] = True
            from .game_over import GameOver
            return GameOver(self.logic.score, self.main_menu, win=True)
        
        if self.logic.is_lose():
            sound.stop_bgm()
            from .game_over import GameOver
            return GameOver(self.logic.score, self.main_menu, win=False)
        
        return self

    def handle_event(self, event):
        mouse_pos = pygame.mouse.get_pos()
        
        offset_x = getattr(C, 'DRAW_OFFSET_X', 0)
        offset_y = getattr(C, 'DRAW_OFFSET_Y', 0)
        scale = C.SCALE
        
        if scale == 0:
            scale = 1.0
            
        game_mouse_x = (mouse_pos[0] - offset_x) / scale
        game_mouse_y = (mouse_pos[1] - offset_y) / scale
        game_mouse_pos = (game_mouse_x, game_mouse_y)
        
        # 检查暂停按钮
        pause_btn_size = int(50 * scale)
        pause_btn_x = int(720 * scale + offset_x)
        pause_btn_y = int(20 * scale + offset_y)
        pause_btn_rect = pygame.Rect(pause_btn_x, pause_btn_y, pause_btn_size, pause_btn_size)
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if pause_btn_rect.collidepoint(mouse_pos):
                sound.play_sfx('点击1')
                self.paused = not self.paused
                if self.paused:
                    from .pause import PauseMenu
                    self.pause_menu = PauseMenu(self.main_menu, self.level_num)
                return self
        
        if self.paused:
            if self.pause_menu:
                result = self.pause_menu.handle_event(event)
                if result == "resume":
                    self.paused = False
                    self.pause_menu = None
                elif result == "restart":
                    from .level import Level
                    return Level(self.level_num, self.main_menu)
                elif result == "quit":
                    from .main_menu import MainMenu
                    menu_kwargs = {}
                    if self.main_menu:
                        menu_kwargs = {"unlocked": self.main_menu.unlocked}
                    return MainMenu(**menu_kwargs)
            return self
        
        burger_top = 440 - (len(self.logic.stack) * 10)
        dynamic_board_rect = pygame.Rect(
            360,
            burger_top - 50,
            100,
            200
        )

        if event.type == pygame.MOUSEBUTTONDOWN:
            grill_clicked_result = self.grill.handle_click(game_mouse_pos)
            if grill_clicked_result is not None:
                self.dragging_ing = DraggableIngredient(grill_clicked_result["name"])
                self.dragging_ing.start_drag(game_mouse_pos)
                self.dragging_ing.is_cooked = True

            if self.logic.stack:
                burger_width = 64
                burger_height = 64 + (len(self.logic.stack) - 1) * 10
                base_x = 390
                base_y = 500 - (len(self.logic.stack) - 1) * 10
                
                burger_rect = pygame.Rect(base_x, base_y, burger_width, burger_height)
                inflate_x = 30
                inflate_y = 30
                burger_rect = burger_rect.inflate(inflate_x, inflate_y)
                
                if burger_rect.collidepoint(game_mouse_pos):
                    self.dragging_burger = True
                    self.burger_drag_pos = game_mouse_pos
                    return self

            clicked_ing = get_clicked_ingredient(game_mouse_pos)
            if clicked_ing:
                self.dragging_ing = DraggableIngredient(clicked_ing)
                self.dragging_ing.start_drag(game_mouse_pos)
                self.dragging_ing.is_cooked = False

        elif event.type == pygame.MOUSEMOTION:
            if self.dragging_ing:
                self.dragging_ing.update_drag(game_mouse_pos)
            elif self.dragging_burger:
                self.burger_drag_pos = game_mouse_pos

        elif event.type == pygame.MOUSEBUTTONUP:
            if self.dragging_ing:
                self.dragging_ing.stop_drag()
                if self.dragging_ing.name == "肉片" and self.grill.rect.collidepoint(game_mouse_pos):
                    self.grill.add_patty()
                    sound.play_sfx('煎肉')
                elif self.dragging_ing.rect.colliderect(dynamic_board_rect):
                    sound.play_sfx('组装')
                    if self.dragging_ing.name == "肉片" and self.dragging_ing.is_cooked:
                        self.logic.add_ingredient_with_state({
                            "name": "肉片",
                            "cooked": True,
                            "failed": False,
                            "overcooked": False
                        })
                    else:
                        self.logic.add_ingredient(self.dragging_ing.name)
                self.dragging_ing = None

            elif self.dragging_burger:
                self.dragging_burger = False
                
                # ===================== 垃圾桶功能（只加这一段） =====================
                if self.trash_rect.collidepoint(game_mouse_pos):
                    self.logic.reset_burger()
                # ==================================================================
                
                else:
                    customer_rect = pygame.Rect(620, 220, 160, 240)
                    if customer_rect.collidepoint(game_mouse_pos):
                        if self.logic.check_order():
                            sound.play_sfx('订单正确')
                            sound.play_sfx('咀嚼')
                            self.logic.reset_burger()

            self.cooked_patty = None

        return self

    def check_level_end(self):
        if self.logic.is_win():
            sound.stop_bgm()
            if self.main_menu and self.logic.level_num < 3:
                self.main_menu.unlocked[self.logic.level_num] = True
            from .game_over import GameOver
            return GameOver(self.logic.score, self.main_menu, win=True)
        
        if self.logic.is_lose():
            sound.stop_bgm()
            from .game_over import GameOver
            return GameOver(self.logic.score, self.main_menu, win=False)
        
        return self

    def check_end(self):
        return self.check_level_end()