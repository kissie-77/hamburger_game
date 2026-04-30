import pygame
from .. import setup
from .. import constants as C

class Intro:
    def __init__(self):
        # 加载三张图片
        self.images = [
            setup.GRAPHICS['plot1'],
            setup.GRAPHICS['plot2'],
            setup.GRAPHICS['plot3']
        ]
        
        # 缩小图片到合适大小
        scale_factor = 0.4  # 缩小到原来的70%
        self.images = [
            pygame.transform.scale(img, (int(img.get_width() * scale_factor), int(img.get_height() * scale_factor)))
            for img in self.images
        ]
        
        # 初始化变量
        self.current_image = 0
        self.image_timer = 0
        self.image_duration = 100  # 每张图片显示的帧数（5秒）
        
        # 跳过提示文本
        self.font = pygame.font.SysFont(None, 36)
        self.skip_text = self.font.render("Press any key to skip", True, (255, 255, 255))
        
    def update(self, screen):
        # 清空屏幕
        screen.fill((0, 0, 0))
        
        # 获取当前图片
        current_img = self.images[self.current_image]
        
        # 计算图片位置，使其居中显示
        img_rect = current_img.get_rect()
        screen_rect = screen.get_rect()
        img_x = (screen_rect.width - img_rect.width) // 2
        img_y = (screen_rect.height - img_rect.height) // 2
        
        # 绘制图片
        screen.blit(current_img, (img_x, img_y))
        
        # 绘制跳过提示
        skip_x = (screen_rect.width - self.skip_text.get_width()) // 2
        skip_y = screen_rect.height - 50
        screen.blit(self.skip_text, (skip_x, skip_y))
        
        # 更新计时器和图片
        self.image_timer += 1
        if self.image_timer >= self.image_duration:
            self.image_timer = 0
            self.current_image += 1
            
            # 如果所有图片都显示完毕，切换到主菜单
            if self.current_image >= len(self.images):
                from .main_menu import MainMenu
                return MainMenu()
        
        return self
    
    def handle_event(self, event):
        # 处理键盘事件，允许用户跳过动画
        if event.type == pygame.KEYDOWN:
            from .main_menu import MainMenu
            return MainMenu()
        
        # 处理鼠标事件，允许用户点击跳过动画
        if event.type == pygame.MOUSEBUTTONDOWN:
            from .main_menu import MainMenu
            return MainMenu()
        
        return self
