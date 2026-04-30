import pygame
from .. import setup

# 食材映射（拖动时显示的图片）
INGREDIENT_MAP = {
    "番茄片": "tomato",
    "洋葱片": "onion",
    "生菜": "lettuce",
    "脆黄瓜": "cucumber",
    "腌黄瓜": "pickle",
    "肉片": "patty",
    "面包底": "bread_b",
    "面包顶": "bread_t",
    "番茄酱": "Ketchup"
}

# 汉堡堆叠时显示的图片映射（番茄酱使用不同的图片）
STACK_INGREDIENT_MAP = {
    "番茄片": "tomato",
    "洋葱片": "onion",
    "生菜": "lettuce",
    "脆黄瓜": "cucumber",
    "腌黄瓜": "pickle",
    "肉片": "patty",
    "面包底": "bread_b",
    "面包顶": "bread_t",
    "番茄酱": "KetchupOn"
}

# 基准食材点击区域（800x600设计分辨率）- 永远不变！
BASE_INGREDIENT_AREAS = {
    "番茄片": pygame.Rect(85, 360, 90, 45),
    "洋葱片": pygame.Rect(185, 360, 80, 45),
    "生菜": pygame.Rect(280, 360, 75, 45),
    "脆黄瓜": pygame.Rect(375, 360, 80, 45),
    "腌黄瓜": pygame.Rect(475, 360, 90, 45),
    "肉片": pygame.Rect(570, 360, 90, 45),
    "番茄酱": pygame.Rect(660, 405, 90, 45),
    "面包底": pygame.Rect(575, 425, 80, 45),
    "面包顶": pygame.Rect(600, 475, 80, 40),
}
INGREDIENT_DRAG_SIZE = (64, 64)

class DraggableIngredient:
    def __init__(self, name):
        self.name = name
        img_key = INGREDIENT_MAP[name]
        self.image = setup.GRAPHICS[img_key]
        # 注意：这里不再乘以缩放系数！
        self.image = pygame.transform.scale(self.image, INGREDIENT_DRAG_SIZE)
        self.rect = self.image.get_rect()
        self.is_dragging = False

    def start_drag(self, mouse_pos):
        self.is_dragging = True
        self.rect.center = mouse_pos

    def update_drag(self, mouse_pos):
        if self.is_dragging:
            self.rect.center = mouse_pos

    def stop_drag(self):
        self.is_dragging = False

    def draw(self, screen):
        # 注意：这里直接blit，不处理缩放！缩放由level.py统一处理
        screen.blit(self.image, self.rect)

def get_clicked_ingredient(mouse_pos):
    """
    检测点击的食材
    mouse_pos: 设计分辨率坐标 (800x600坐标系)
    """
    for name, base_rect in BASE_INGREDIENT_AREAS.items():
        if base_rect.collidepoint(mouse_pos):
            print(f"点击到: {name}, 坐标: {mouse_pos}")  # 调试用，看坐标是否正确
            return name
    return None

# 这个类也完全移除缩放依赖
class IngredientSprite:
    def __init__(self, name, x, y):
        self.image = setup.GRAPHICS[name]
        # 固定64x64，不缩放！
        self.image = pygame.transform.scale(self.image, (64, 64))
        self.rect = self.image.get_rect(center=(x, y))
    
    def draw(self, screen):
        screen.blit(self.image, self.rect)