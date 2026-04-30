# source/states/plot.py
import pygame
import os
from .. import setup
from .. import constants as C

class PlotState:
    def __init__(self):
        """初始化剧情状态"""
        # 剧情图片列表
        self.plots = []
        self.current_plot_index = 0
        self.load_plots()
        
        # 控制变量
        self.plot_duration = 3000  # 每张图片显示3秒（毫秒）
        self.start_time = pygame.time.get_ticks()
        self.can_skip = True  # 是否允许跳过
        self.finished = False  # 是否已完成所有剧情
        
        # 文字提示
        self.skip_font = pygame.font.SysFont("SimHei", 20)
        self.skip_text = "点击鼠标或按任意键跳过"
        
        # 淡入淡出效果
        self.alpha = 0  # 透明度（0-255）
        self.fade_speed = 5  # 淡入速度
        self.fade_state = "in"  # "in"淡入, "show"显示, "out"淡出
        
    def load_plots(self):
        """加载所有剧情图片"""
        from source import constants as C
        
        plot_files = [
            "resources/graphics/plot1.png",
            "resources/graphics/plot2.png", 
            "resources/graphics/plot3.png"
        ]
        
        for plot_path in plot_files:
            try:
                # 尝试加载图片
                image = pygame.image.load(plot_path)
                # 缩放到屏幕大小
                image = pygame.transform.scale(image, (C.SCREEN_W, C.SCREEN_H))
                self.plots.append(image)
            except Exception as e:
                print(f"警告: 无法加载剧情图片 {plot_path}: {e}")
                # 创建一张蓝色占位图片
                placeholder = pygame.Surface((C.SCREEN_W, C.SCREEN_H))
                placeholder.fill((0, 0, 100))  # 深蓝色背景
                
                # 在占位图上添加文字
                font = pygame.font.SysFont("SimHei", 30)
                text = font.render(f"剧情图片未找到: {plot_path}", True, (255, 255, 255))
                text_rect = text.get_rect(center=(C.SCREEN_W//2, C.SCREEN_H//2))
                placeholder.blit(text, text_rect)
                
                self.plots.append(placeholder)
        
        # 如果没有剧情图片，直接标记完成
        if len(self.plots) == 0:
            self.finished = True
    
    def next_plot(self):
        """切换到下一张剧情图片"""
        if self.fade_state == "show":  # 只有在显示阶段才能切换
            self.fade_state = "out"  # 开始淡出
            self.alpha = 255  # 从完全不透明开始淡出
    
    def handle_event(self, event):
        """处理事件"""
        if self.finished:
            return
            
        # 允许跳过剧情
        if self.can_skip:
            if event.type == pygame.KEYDOWN:
                # 按任意键跳过当前图片
                self.next_plot()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # 点击鼠标跳过当前图片
                self.next_plot()
    
    def update(self):
        """更新剧情状态"""
        if self.finished or len(self.plots) == 0:
            return
            
        # 处理淡入淡出效果
        if self.fade_state == "in":
            # 淡入效果
            self.alpha += self.fade_speed
            if self.alpha >= 255:
                self.alpha = 255
                self.fade_state = "show"
                self.start_time = pygame.time.get_ticks()  # 记录开始显示时间
                
        elif self.fade_state == "show":
            # 显示阶段，检查是否超时自动切换
            current_time = pygame.time.get_ticks()
            if current_time - self.start_time >= self.plot_duration:
                # 自动切换到下一张
                self.next_plot()
                
        elif self.fade_state == "out":
            # 淡出效果
            self.alpha -= self.fade_speed
            if self.alpha <= 0:
                self.alpha = 0
                # 切换到下一张图片或结束
                self.current_plot_index += 1
                
                if self.current_plot_index >= len(self.plots):
                    # 所有剧情播放完毕
                    self.finished = True
                else:
                    # 开始下一张的淡入
                    self.fade_state = "in"
    
    def draw(self, screen):
        """绘制剧情画面"""
        if self.finished or len(self.plots) == 0:
            return
            
        # 获取当前剧情图片
        current_plot = self.plots[self.current_plot_index]
        
        # 应用透明度
        if self.alpha < 255:
            # 创建一个临时surface应用透明度
            temp_surface = pygame.Surface((C.SCREEN_W, C.SCREEN_H), pygame.SRCALPHA)
            temp_surface.fill((0, 0, 0, 0))  # 透明背景
            plot_with_alpha = current_plot.copy()
            plot_with_alpha.set_alpha(self.alpha)
            temp_surface.blit(plot_with_alpha, (0, 0))
            screen.blit(temp_surface, (0, 0))
        else:
            # 完全显示
            screen.blit(current_plot, (0, 0))
        
        # 绘制跳过提示（在显示阶段）
        if self.can_skip and self.fade_state == "show":
            skip_surface = self.skip_font.render(self.skip_text, True, (255, 255, 255))
            skip_rect = skip_surface.get_rect()
            skip_rect.bottomright = (C.SCREEN_W - 20, C.SCREEN_H - 20)
            
            # 添加半透明背景
            bg_rect = skip_rect.inflate(20, 10)
            bg_surface = pygame.Surface(bg_rect.size, pygame.SRCALPHA)
            bg_surface.fill((0, 0, 0, 150))  # 半透明黑色
            screen.blit(bg_surface, bg_rect)
            
            # 绘制文字
            screen.blit(skip_surface, skip_rect)
        
        # 绘制进度指示器
        self.draw_progress_indicator(screen)
    
    def draw_progress_indicator(self, screen):
        """绘制进度指示器（底部小圆点）"""
        if len(self.plots) > 1:
            dot_radius = 5
            dot_spacing = 15
            total_width = len(self.plots) * (dot_radius * 2 + dot_spacing) - dot_spacing
            start_x = (C.SCREEN_W - total_width) // 2 + dot_radius
            
            for i in range(len(self.plots)):
                x = start_x + i * (dot_radius * 2 + dot_spacing)
                y = C.SCREEN_H - 30
                
                if i == self.current_plot_index:
                    # 当前剧情点（实心圆）
                    pygame.draw.circle(screen, (255, 255, 255), (x, y), dot_radius)
                else:
                    # 其他剧情点（空心圆）
                    pygame.draw.circle(screen, (200, 200, 200), (x, y), dot_radius, 1)
    
    def is_finished(self):
        """检查剧情是否播放完毕"""
        return self.finished