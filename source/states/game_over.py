import pygame
from .. import setup
from .. import constants as C
from ..sound import sound  # 导入音效模块

class GameOver:
    def __init__(self, score, main_menu=None, win=False):  # 新增win参数，适配调用
        self.score = score
        self.main_menu = main_menu
        self.win = win  # 接收胜负状态
        self.next_state = None  # 初始化要切换的状态
        
        # 加载背景图，增加异常处理
        try:
            self.bg = setup.GRAPHICS['gameover']
        except KeyError:
            # 备用背景（根据胜负区分颜色）
            self.bg = pygame.Surface((600, 400))
            self.bg.fill((50, 80, 50) if win else (80, 50, 50))  # 胜利绿/失败红
        
        # 适配全局缩放系数，不再固定窗口尺寸
        self.base_window_width = 600
        self.base_window_height = 400
        self.window_width = int(self.base_window_width * C.SCALE)
        self.window_height = int(self.base_window_height * C.SCALE)
        self.window_rect = pygame.Rect(
            (C.SCREEN_W - self.window_width) // 2,
            (C.SCREEN_H - self.window_height) // 2,
            self.window_width,
            self.window_height
        )
        
        # 按钮配置（适配缩放）
        base_btn_width = 120
        base_btn_height = 50
        btn_width = int(base_btn_width * C.SCALE)
        btn_height = int(base_btn_height * C.SCALE)
        btn_y = self.window_rect.y + int(280 * C.SCALE)
        spacing = int(20 * C.SCALE)
        
        # 按钮矩形（优化坐标计算）
        self.restart_btn = pygame.Rect(
            self.window_rect.x + int(60 * C.SCALE), btn_y, btn_width, btn_height
        )
        self.menu_btn = pygame.Rect(
            self.restart_btn.right + spacing, btn_y, btn_width, btn_height
        )
        self.next_level_btn = pygame.Rect(
            self.menu_btn.right + spacing, btn_y, btn_width, btn_height
        )
        
        # 当前关卡计算
        self.current_level = 1
        self.max_level = 3  # 定义最大关卡数
        if self.main_menu and hasattr(self.main_menu, 'unlocked'):
            # 找到最后一个解锁的关卡
            unlocked_levels = [i + 1 for i, unlocked in enumerate(self.main_menu.unlocked) if unlocked]
            self.current_level = max(unlocked_levels) if unlocked_levels else 1
        
        # 修复光标缩放（改为缩小8倍，和注释一致）
        self.cursor_img = None
        cursor_img = setup.GRAPHICS.get('item_objects')
        if cursor_img:
            scale_factor = 100  # 正确的缩小倍数
            new_size = (
                cursor_img.get_width() // scale_factor,
                cursor_img.get_height() // scale_factor
            )
            self.cursor_img = pygame.transform.scale(cursor_img, new_size)
        
        # 预加载字体（使用黑体适配中文，加缩放）
        self.score_font = pygame.font.SysFont('SimHei', int(60 * C.SCALE))
        self.btn_font = pygame.font.SysFont('SimHei', int(30 * C.SCALE))
        
        # 播放胜负音效（根据win状态）
        try:
            if self.win:
                sound.play_sound('win')  # 替换为你的胜利音效key
            else:
                sound.play_sound('lose')  # 替换为你的失败音效key
        except:
            pass  # 无音效文件时不报错

    def update(self, screen):
        # 绘制半透明遮罩
        overlay = pygame.Surface((C.SCREEN_W, C.SCREEN_H), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        screen.blit(overlay, (0, 0))
        
        # 绘制游戏结束窗口背景（适配缩放）
        bg_scaled = pygame.transform.scale(self.bg, (self.window_width, self.window_height))
        screen.blit(bg_scaled, self.window_rect.topleft)
        
        # 显示最终分数（区分胜负文字）
        title_text = "胜利！" if self.win else "失败！"
        title_surf = self.score_font.render(title_text, True, (255, 215, 0) if self.win else (220, 20, 60))
        title_rect = title_surf.get_rect(center=(C.SCREEN_W // 2, self.window_rect.y + int(60 * C.SCALE)))
        screen.blit(title_surf, title_rect)
        
        score_text = self.score_font.render(f"最终得分: {self.score}", True, (255, 255, 255))
        score_rect = score_text.get_rect(center=(C.SCREEN_W // 2, self.window_rect.y + int(120 * C.SCALE)))
        screen.blit(score_text, score_rect)
        
        # 绘制按钮（区分可用/不可用状态）
        # 重新开始按钮（始终可用）
        pygame.draw.rect(screen, (100, 100, 100), self.restart_btn)
        pygame.draw.rect(screen, (200, 200, 200), self.restart_btn, 2)
        
        # 菜单按钮（始终可用）
        pygame.draw.rect(screen, (100, 100, 100), self.menu_btn)
        pygame.draw.rect(screen, (200, 200, 200), self.menu_btn, 2)
        
        # 下一关按钮（根据关卡状态决定是否可用）
        next_btn_color = (50, 50, 50) if self.current_level >= self.max_level else (100, 100, 100)
        pygame.draw.rect(screen, next_btn_color, self.next_level_btn)
        pygame.draw.rect(screen, (200, 200, 200), self.next_level_btn, 2)
        
        # 绘制按钮文字
        restart_text = self.btn_font.render("重新开始", True, (255, 255, 255))
        menu_text = self.btn_font.render("返回菜单", True, (255, 255, 255))
        # 下一关文字（不可用时变灰色）
        next_text_color = (150, 150, 150) if self.current_level >= self.max_level else (255, 255, 255)
        next_text = self.btn_font.render("下一关", True, next_text_color)
        
        screen.blit(restart_text, restart_text.get_rect(center=self.restart_btn.center))
        screen.blit(menu_text, menu_text.get_rect(center=self.menu_btn.center))
        screen.blit(next_text, next_text.get_rect(center=self.next_level_btn.center))
        
        # 绘制自定义光标
        mx, my = pygame.mouse.get_pos()
        if self.cursor_img:
            # 光标居中在鼠标位置
            cursor_x = mx - self.cursor_img.get_width() // 2
            cursor_y = my - self.cursor_img.get_height() // 2
            screen.blit(self.cursor_img, (cursor_x, cursor_y))
        
        # 返回要切换的状态（无则返回自身）
        return_state = self.next_state if self.next_state else self
        self.next_state = None  # 重置next_state，避免重复切换
        return return_state

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = pygame.mouse.get_pos()
            
            # 重新开始按钮
            if self.restart_btn.collidepoint(mouse_pos):
                sound.play_sfx('点击1')
                from .level import Level
                self.next_state = Level(self.current_level, self.main_menu)
            
            # 回到菜单按钮
            elif self.menu_btn.collidepoint(mouse_pos):
                sound.play_sfx('点击1')
                from .main_menu import MainMenu
                menu_kwargs = {}
                if self.main_menu:
                    menu_kwargs = {"game_result": "game_over", "unlocked": self.main_menu.unlocked}
                self.next_state = MainMenu(** menu_kwargs)
            
            # 下一关按钮（仅当前关卡小于最大关卡时可用）
            elif self.next_level_btn.collidepoint(mouse_pos) and self.current_level < self.max_level:
                sound.play_sfx('点击1')
                from .level import Level
                next_level = self.current_level + 1
                self.next_state = Level(next_level, self.main_menu)
        
        return self