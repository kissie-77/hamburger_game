import pygame
from .. import setup
from .. import constants as C

class Customer(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # ========== 核心修复1：正确加载透明底图片 ==========
        # 强制加载为带Alpha通道的格式，避免透明通道丢失
        self.image_base = setup.GRAPHICS['customer'].convert_alpha()
        
        # ========== 裁剪360y坐标以下的部分（保留Alpha） ==========
        # 设计分辨率800x600，360是操作台分界线
        cut_y_design = 380
        # 计算裁剪比例（设计分辨率y轴比例）
        cut_ratio = cut_y_design / 600
        # 原图高度对应设计分辨率600，计算裁剪的像素y值
        cut_pixel_y = int(self.image_base.get_height() * cut_ratio)
        
        # 确保裁剪区域不超出图片范围
        cut_pixel_y = min(cut_pixel_y, self.image_base.get_height())
        
        # 裁剪：只保留360以上的部分，subsurface保留Alpha通道
        self.image_base = self.image_base.subsurface(
            pygame.Rect(0, 0, self.image_base.get_width(), cut_pixel_y)
        )
        
        # ========== 缩小0.9倍（保留Alpha） ==========
        scale_factor = 0.6
        new_size = (
            int(self.image_base.get_width() * scale_factor),
            int(self.image_base.get_height() * scale_factor)
        )
        # 使用SCALE_SMOOTH缩放，同时保留Alpha通道
        self.image_base = pygame.transform.smoothscale(
            self.image_base, new_size
        ).convert_alpha()
        
        # 基准坐标（800x600）
        self.base_x = x
        self.base_y = y
        self.rect_base = self.image_base.get_rect(center=(x, y))
        self.state = "waiting"
        self.font_base = pygame.font.Font(None, 26)

        # 原始等待条尺寸（800x600基准）
        self.wait_bar_width_base = 80
        self.wait_bar_height_base = 8

    def update(self):
        pass

    def draw(self, screen, wait_time, wait_max):
        # 计算缩放比例
        scale_x = C.SCALE_X
        scale_y = C.SCALE_Y
        
        # ========== 核心修复2：缩放时保留Alpha通道 ==========
        scaled_size = (
            int(self.image_base.get_width() * scale_x),
            int(self.image_base.get_height() * scale_y)
        )
        # 平滑缩放 + 强制保留Alpha通道
        scaled_image = pygame.transform.smoothscale(
            self.image_base, scaled_size
        ).convert_alpha()
        
        # 顾客位置缩放
        scaled_rect = scaled_image.get_rect(
            center=(
                int(self.base_x * scale_x),
                int(self.base_y * scale_y)
            )
        )
        
        # ========== 核心修复3：正确绘制透明底图片 ==========
        # 直接blit，screen需是带Alpha的Surface（游戏主屏幕默认支持）
        screen.blit(scaled_image, scaled_rect)

        # 3. 状态文字缩放
        scaled_font_size = int(26 * min(scale_x, scale_y))
        scaled_font = pygame.font.Font(None, scaled_font_size)
        
        if self.state == "happy":
            text = scaled_font.render("Thanks!", True, (0,255,0))
        elif self.state == "angry":
            text = scaled_font.render("Oops!", True, (255,0,0))
        else:
            text = scaled_font.render("Order?", True, (255,255,255))
        
        text_x = int(scaled_rect.centerx - text.get_width()//2)
        text_y = int(scaled_rect.top - 35 * scale_y)
        screen.blit(text, (text_x, text_y))

        # 4. 等待条缩放
        ratio = wait_time / wait_max
        wait_bar_width = int(self.wait_bar_width_base * scale_x)
        wait_bar_height = int(self.wait_bar_height_base * scale_y)
        bar_x = int(scaled_rect.centerx - wait_bar_width//2)
        bar_y = int(scaled_rect.top - 60 * scale_y)

        # 绘制等待条
        pygame.draw.rect(screen, (80,80,80), (bar_x, bar_y, wait_bar_width, wait_bar_height))
        fill_width = int(wait_bar_width * ratio)
        color = (0,255,0) if ratio>0.6 else (255,255,0) if ratio>0.3 else (255,0,0)
        pygame.draw.rect(screen, color, (bar_x, bar_y, fill_width, wait_bar_height))
        border_width = int(2 * min(scale_x, scale_y))
        pygame.draw.rect(screen, (255,255,255), (bar_x, bar_y, wait_bar_width, wait_bar_height), border_width)

    def reset(self):
        self.base_x = 800
        self.base_y = 300
        self.rect_base.center = (800, 300)
        self.state = "waiting"