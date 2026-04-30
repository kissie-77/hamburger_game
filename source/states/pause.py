import pygame
from .. import setup
from .. import constants as C
from ..sound import sound

class PauseMenu:
    def __init__(self, main_menu=None, level_num=1):
        self.main_menu = main_menu
        self.level_num = level_num
        self.next_state = None
        
        self.base_window_width = 400
        self.base_window_height = 300
        self.window_width = int(self.base_window_width * C.SCALE)
        self.window_height = int(self.base_window_height * C.SCALE)
        self.window_rect = pygame.Rect(
            (C.SCREEN_W - self.window_width) // 2,
            (C.SCREEN_H - self.window_height) // 2,
            self.window_width,
            self.window_height
        )
        
        base_btn_width = 200
        base_btn_height = 50
        btn_width = int(base_btn_width * C.SCALE)
        btn_height = int(base_btn_height * C.SCALE)
        btn_x = self.window_rect.x + (self.window_width - btn_width) // 2
        
        self.resume_btn = pygame.Rect(
            btn_x, self.window_rect.y + int(60 * C.SCALE), btn_width, btn_height
        )
        self.restart_btn = pygame.Rect(
            btn_x, self.window_rect.y + int(130 * C.SCALE), btn_width, btn_height
        )
        self.quit_btn = pygame.Rect(
            btn_x, self.window_rect.y + int(200 * C.SCALE), btn_width, btn_height
        )
        
        self.title_font = pygame.font.SysFont('SimHei', int(40 * C.SCALE))
        self.btn_font = pygame.font.SysFont('SimHei', int(30 * C.SCALE))
        
        self.prev_level_state = None
        
        # 添加光标
        self.cursor_img = None
        cursor_img = setup.GRAPHICS.get('item_objects')
        if cursor_img:
            scale_factor = 100
            new_size = (
                cursor_img.get_width() // scale_factor,
                cursor_img.get_height() // scale_factor
            )
            self.cursor_img = pygame.transform.scale(cursor_img, new_size)
    
    def update(self, screen):
        overlay = pygame.Surface((C.SCREEN_W, C.SCREEN_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        
        pygame.draw.rect(screen, (40, 40, 40), self.window_rect)
        pygame.draw.rect(screen, (200, 200, 200), self.window_rect, 3)
        
        title_text = "游戏暂停"
        title_surf = self.title_font.render(title_text, True, (255, 215, 0))
        title_rect = title_surf.get_rect(center=(C.SCREEN_W // 2, self.window_rect.y + int(30 * C.SCALE)))
        screen.blit(title_surf, title_rect)
        
        pygame.draw.rect(screen, (60, 60, 60), self.resume_btn)
        pygame.draw.rect(screen, (200, 200, 200), self.resume_btn, 2)
        pygame.draw.rect(screen, (60, 60, 60), self.restart_btn)
        pygame.draw.rect(screen, (200, 200, 200), self.restart_btn, 2)
        pygame.draw.rect(screen, (60, 60, 60), self.quit_btn)
        pygame.draw.rect(screen, (200, 200, 200), self.quit_btn, 2)
        
        resume_text = self.btn_font.render("继续游戏", True, (255, 255, 255))
        restart_text = self.btn_font.render("重新开始", True, (255, 255, 255))
        quit_text = self.btn_font.render("退出游戏", True, (255, 255, 255))
        
        screen.blit(resume_text, resume_text.get_rect(center=self.resume_btn.center))
        screen.blit(restart_text, restart_text.get_rect(center=self.restart_btn.center))
        screen.blit(quit_text, quit_text.get_rect(center=self.quit_btn.center))
        
        # 绘制自定义光标
        mx, my = pygame.mouse.get_pos()
        if self.cursor_img:
            cursor_x = mx - self.cursor_img.get_width() // 2
            cursor_y = my - self.cursor_img.get_height() // 2
            screen.blit(self.cursor_img, (cursor_x, cursor_y))
        
        return_state = self.next_state if self.next_state else self
        self.next_state = None
        return return_state
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            
            if self.resume_btn.collidepoint(mouse_pos):
                sound.play_sfx('点击1')
                return "resume"
            elif self.restart_btn.collidepoint(mouse_pos):
                sound.play_sfx('点击1')
                return "restart"
            elif self.quit_btn.collidepoint(mouse_pos):
                sound.play_sfx('点击1')
                return "quit"
        
        return self
