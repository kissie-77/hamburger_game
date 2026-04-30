import pygame
from .. import setup
from .. import constants as C

class InfoPanel:
    def __init__(self):
        # 计算缩放后的字体大小
        scale = min(C.SCALE_X, C.SCALE_Y)
        # ========== 核心修改：替换为支持中文/数字的字体 ==========
        # 替换所有 Font(None, xxx) 为 SysFont("simhei", xxx)
        self.font_large = pygame.font.SysFont("simhei", int(36 * scale))  # 原 Font(None, 36)
        self.font_mid = pygame.font.SysFont("simhei", int(26 * scale))    # 原 Font(None, 26)
        self.font_small = pygame.font.SysFont("simhei", int(24 * scale))  # 原 Font(None, 24)

        # 订单UI资源（你需要这些图）
        self.order_bg = setup.GRAPHICS["order_paper"]
        # 缩放订单背景
        bg_size = (int(200 * C.SCALE_X), int(220 * C.SCALE_Y))
        self.order_bg = pygame.transform.scale(self.order_bg, bg_size)
        
        # 缩放图标尺寸
        icon_size = (int(24 * scale), int(24 * scale))
        self.icons = {
            "tomato": pygame.transform.scale(setup.GRAPHICS["tomato"], icon_size),
            "onion": pygame.transform.scale(setup.GRAPHICS["onion"], icon_size),
            "lettuce": pygame.transform.scale(setup.GRAPHICS["lettuce"], icon_size),
            "cucumber": pygame.transform.scale(setup.GRAPHICS["cucumber"], icon_size),
            "pickle": pygame.transform.scale(setup.GRAPHICS["pickle"], icon_size),
            "patty": pygame.transform.scale(setup.GRAPHICS["patty"], icon_size),
            "Ketchup": pygame.transform.scale(setup.GRAPHICS["KetchupOn"], icon_size),
        }
        # ========== 补充：bold_x 也替换为支持的字体 ==========
        self.bold_x = pygame.font.SysFont("simhei", int(24 * scale))
        self.bold_x.set_bold(True)

    def draw_hud(self, screen, level_num, score, wrong, max_wrong, time_left, target_score):
        # 缩放HUD文字位置
        x_pos = int(300 * C.SCALE_X)
        y1_pos = int(30 * C.SCALE_Y)
        y2_pos = int(60 * C.SCALE_Y)
        
        # 【修改：文字颜色改为黑色 (0,0,0)】
        if level_num == 1:
            txt = f"关卡 1：达到 {target_score} 分通关"
        elif level_num == 2:
            txt = f"关卡 2：{int(time_left)} 秒内 {target_score} 分"
        else:
            txt = f"无尽模式 - 错误 {wrong}/{max_wrong}"
        
        # 重新创建字体（确保缩放生效）
        scale = min(C.SCALE_X, C.SCALE_Y)
        self.font_small = pygame.font.SysFont("simhei", int(24 * scale))
        
        surf = self.font_small.render(txt, True, (0,0,0))  # 原 (255,255,255) 改为黑色
        screen.blit(surf, (x_pos, y1_pos))
        screen.blit(self.font_small.render(f"分数：{score}", True, (0,0,0)), (x_pos, y2_pos))  # 改为黑色

    def draw_order(self, screen, order):
        # 缩放订单位置
        scale = min(C.SCALE_X, C.SCALE_Y)
        x = int(20 * C.SCALE_X)
        y = int(20 * C.SCALE_Y)
        
        # 重新创建字体
        self.font_mid = pygame.font.SysFont("simhei", int(26 * scale))
        self.font_small = pygame.font.SysFont("simhei", int(24 * scale))
        self.bold_x = pygame.font.SysFont("simhei", int(24 * scale))
        self.bold_x.set_bold(True)
        
        # 只改这里：图标 + x + 数量（文字已为黑色，无需修改）
        screen.blit(self.order_bg, (x, y))

        
        y_offset = int(45 * scale)
        icon_gap = int(30 * scale)
        
        for ing_name, qty in order:
            if ing_name in self.icons:
                # ========== 2. 食材图标往右移20像素：原20 → 40 ==========
                icon_x = int(x + 65 * scale)  # 改这里！20→40（相当于+20像素）
                icon_y = int(y + y_offset)
                screen.blit(self.icons[ing_name], (icon_x, icon_y))
            
            # 数量x和数字也同步往右移（保持对齐）
            x_surf = self.bold_x.render("x", True, (0,0,0))
            x_x = int(x + 100 * scale)  # 原55→75（同步+20）
            x_y = int(y + y_offset + 2 * scale)
            screen.blit(x_surf, (x_x, x_y))
            
            qty_surf = self.font_small.render(f"{qty}", True, (0,0,0))
            qty_x = int(x + 120 * scale)  # 原75→95（同步+20）
            qty_y = int(y + y_offset + 2 * scale)
            screen.blit(qty_surf, (qty_x, qty_y))
            
            y_offset += icon_gap

    def draw_feedback(self, screen, text):
        # 【修改：提示文字改为黑色 (0,0,0)】
        if text:
            scale = min(C.SCALE_X, C.SCALE_Y)
            self.font_large = pygame.font.SysFont("simhei", int(36 * scale))
            surf = self.font_large.render(text, True, (0,0,0))  # 原 (255,255,255) 改为黑色
            x = screen.get_width()//2 - surf.get_width()//2
            y = int(150 * C.SCALE_Y)
            screen.blit(surf, (x, y))