import pygame
from source import setup
from .. import constants as C
from ..util.save import SaveSystem
from ..cursor import Cursor
from ..sound import sound

class MainMenu:
    def __init__(self, game_result=None, unlocked=None):
        # 初始化菜单背景
        self.bg = setup.GRAPHICS['menu_bg']
        #初始化菜单标题
        self.title = setup.GRAPHICS['title_screen']
        #缩放到指定大小
        self.title = pygame.transform.scale(self.title, (350, 160))
        self.bg = pygame.transform.scale(self.bg, (400, 300))
        #开启透明通道
        self.title = self.title.convert_alpha()

        # 全局光标（只创建一次）
        self.cursor = Cursor()

        # 字体
        self.font = pygame.font.SysFont("simhei", 35)
        self.small_font = pygame.font.SysFont("simhei", 32)
        self.tiny_font = pygame.font.SysFont("simhei", 26)

        # 初始化存档系统并获取最高分
        self.save_system = SaveSystem()
        self.high_score = self.save_system.get_high_score()

        # 状态（默认进入关卡选择，而非主菜单）
        self.state = "level_select" if game_result else "menu" 
        # 关卡1默认解锁,后续解锁在level里
        self.unlocked = unlocked if unlocked else [True, False, False]  

        # 按钮
        self.buttons = {
            "start":   {"text": "开始游戏", "rect": None, "hover": False},
            "settings":{"text": "设置",     "rect": None, "hover": False},
            "credits": {"text": "制作人员", "rect": None, "hover": False},
            "quit":    {"text": "退出游戏", "rect": None, "hover": False},
        }


    def update(self,screen):
        mx, my = pygame.mouse.get_pos()
        w, h = screen.get_size()  # 获取当前窗口实时尺寸

        # 绘制背景 + 标题（自动适配屏幕，无黑边）
        scaled_bg = pygame.transform.scale(self.bg, (w, h))  # 背景铺满当前窗口
        screen.blit(scaled_bg, (0, 0))
        title_x = w//2 - self.title.get_width()//2
        screen.blit(self.title, (title_x, 40))

        # 根据状态绘制对应界面
        if self.state == "menu":
            self.update_menu(mx, my, w, h)
            self.draw_menu(screen)
        elif self.state == "level_select":
            self.draw_level_select(screen, w, h)
        elif self.state == "settings":
            self.draw_settings(screen, w, h)
        elif self.state == "credits":
            self.draw_credits(screen, w, h)

        # 绘制全局光标（统一管理）
        self.cursor.update(screen)
        return self

    def update_menu(self, mx, my, w, h):
        # 按钮垂直居中（适配不同窗口大小）
        y = h//2 - 100
        for key in self.buttons:
            btn = self.buttons[key]
            surf = self.font.render(btn["text"], True, (255,255,255))
            btn["rect"] = surf.get_rect(center=(w//2, y))  # 水平居中
            btn["hover"] = btn["rect"].collidepoint(mx, my)
            y += 70

    def draw_menu(self, screen):
        w, h = pygame.display.get_surface().get_size()
        for key in self.buttons:
            btn = self.buttons[key]
            text = btn["text"]
            
            # 1. 先画黑色描边（偏移 2 像素形成轮廓）
            stroke_surf = self.font.render(text, True, (0, 0, 0))
            screen.blit(stroke_surf, (btn["rect"].x + 2, btn["rect"].y + 2))
            
            # 2. 再画正常文字（悬停黄色，默认白色）
            color = (255, 255, 0) if btn["hover"] else (255, 255, 255)
            
            text_surf = self.font.render(text, True, color)
            screen.blit(text_surf, btn["rect"])
        
        # 绘制最高分
        high_score_surf = self.small_font.render(f"最高分: {self.high_score}", True, (255,255,0))
        high_score_rect = high_score_surf.get_rect(center=(w//2, h - 60))
        screen.blit(high_score_surf, high_score_rect)

    def draw_level_select(self, screen, w, h):
        self._draw_overlay(screen, w, h)

        # 关卡文字与位置（适配屏幕）
        levels = [
            ("关卡 1", (w//2, h//2 - 80)),
            ("关卡 2", (w//2, h//2)),
            ("无尽模式", (w//2, h//2 + 80))
        ]

        self.level_buttons = []

        for i, (text, pos) in enumerate(levels):
            unlocked = self.unlocked[i]
            color = (255,255,255) if unlocked else (100,100,100)
            surf = self.font.render(text, True, color)
            rect = surf.get_rect(center=pos)
            screen.blit(surf, rect)
            self.level_buttons.append((rect, unlocked))

        # 返回按钮（适配屏幕）
        back = self.small_font.render("返回主菜单", True, (255,200,0))
        self.back_rect = back.get_rect(center=(w//2, h//2 + 160))
        screen.blit(back, self.back_rect)

    def draw_settings(self, screen, w, h):
        self._draw_overlay(screen, w, h)
        title = self.font.render("设置", True, (255,255,255))
        screen.blit(title, (w//2 - title.get_width()//2, h//2 - 140))

        # 音量条居中（适配屏幕）
        bar_x = w//2 - 130
        screen.blit(self.small_font.render("背景音乐音量", True, (255,255,255)), (bar_x - 120, h//2 - 60))
        pygame.draw.rect(screen, (80,80,80), (bar_x, h//2 - 30, 260, 30))
        pygame.draw.rect(screen, (0,200,0), (bar_x, h//2 - 30, int(260 * sound.bgm_volume), 30))

        screen.blit(self.small_font.render("音效音量", True, (255,255,255)), (bar_x - 120, h//2 + 20))
        pygame.draw.rect(screen, (80,80,80), (bar_x, h//2 + 50, 260, 30))
        pygame.draw.rect(screen, (0,200,0), (bar_x, h//2 + 50, int(260 * sound.sfx_volume), 30))

        back = self.small_font.render("返回主菜单", True, (255,200,0))
        self.back_rect = back.get_rect(center=(w//2, h//2 + 140))
        screen.blit(back, self.back_rect)

    def draw_credits(self, screen, w, h):
        self._draw_overlay(screen, w, h)
        y = h//2 - 120
        lines = [
            "汉堡制作游戏",
            "版本 1.0", "",
            "程序：两位神秘人士",
            "美术：你猜",
            "音乐：你猜", "",
            "感谢游玩！"
        ]
        for line in lines:
            surf = self.small_font.render(line, True, (255,255,255))
            screen.blit(surf, (w//2 - surf.get_width()//2, y))
            y += 36

    def _draw_overlay(self, screen, w, h):
        s = pygame.Surface((w, h))  # 半透明背景铺满当前窗口
        s.set_alpha(200)
        s.fill((0,0,0))
        screen.blit(s, (0,0))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            if self.state == "menu":
                self._handle_menu_click(mx, my)
            elif self.state == "level_select":
                return self._handle_level_click(mx, my)
            elif self.state == "settings":
                self._handle_settings_click(mx, my)
            elif self.state == "credits":
                self.state = "menu"
        return self

    def _handle_menu_click(self, mx, my):
        if self.buttons["start"]["rect"].collidepoint(mx, my):
            sound.play_sfx('点击1')
            self.state = "level_select"
        elif self.buttons["settings"]["rect"].collidepoint(mx, my):
            sound.play_sfx('点击1')
            self.state = "settings"
        elif self.buttons["credits"]["rect"].collidepoint(mx, my):
            sound.play_sfx('点击1')
            self.state = "credits"
        elif self.buttons["quit"]["rect"].collidepoint(mx, my):
            sound.play_sfx('点击1')
            pygame.quit()
            exit()

    def _handle_level_click(self, mx, my):
        for i, (rect, unlocked) in enumerate(self.level_buttons):
            if rect.collidepoint(mx, my) and unlocked:
                sound.play_sfx('点击1')
                from .level import Level
                return Level(level_num=i+1, main_menu=self)
        if self.back_rect.collidepoint(mx, my):
            sound.play_sfx('点击1')
            self.state = "menu"

        return self

    def _handle_settings_click(self, mx, my):
        w, h = pygame.display.get_surface().get_size()
        bar_x = w//2 - 130
        # 音量条点击
        if bar_x <= mx <= bar_x+260 and h//2-30 <= my <= h//2:
            sound.set_bgm_volume((mx - bar_x) / 260)
        if bar_x <= mx <= bar_x+260 and h//2+50 <= my <= h//2+80:
            sound.set_sfx_volume((mx - bar_x) / 260)

        # 返回
        if self.back_rect.collidepoint(mx, my):
            sound.play_sfx('点击1')
            self.state = "menu"