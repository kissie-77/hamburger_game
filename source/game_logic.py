import random
import os
from . import constants as C
from .components.customer import Customer
from .data.game_data import LEVEL_CONFIG
from .data.order import generate_random_order, check_burger_matches_order
from .components.ingredient import INGREDIENT_MAP

class GameLogic:
    def __init__(self, level_num):
        self.level_num = level_num
        self.config = LEVEL_CONFIG[level_num]

        self.order = generate_random_order(level_num)

        self.score = 0
        self.wrong = 0
        self.max_wrong = 3
        self.feedback = ""

        self.time_limit = self.config["time_limit"]
        self.time_left = self.time_limit

        self.stack = []
        self.ingredient_states = {}
        self.burger_x = C.SCREEN_W // 2
        self.burger_y = C.SCREEN_H - 120
        self.dragging = False
        self.dragging_index = -1

        self.customer = Customer(650,280)

        self.wait_time = 600
        self.wait_max = 600

        # ===================== 垃圾桶区域（你给的坐标） =====================
        self.trash_x = 725
        self.trash_y = 545
        self.trash_w = 75
        self.trash_h = 45

    def update_timers(self):
        if self.time_left is not None:
            self.time_left -= 1/60

        if self.wait_time > 0:
            self.wait_time -= 0.3
        else:
            self.wrong += 1
            self.wait_time = self.wait_max
            self.feedback = "顾客等不及了！"
            self.customer.state = "angry"
            self.order = generate_random_order(self.level_num)

    def add_ingredient(self, name):
        if name != "肉片":
            self.stack.append(name)
            self.ingredient_states[name] = {"cooked": True}
        else:
            self.feedback = "肉片必须煎熟才能使用！"
            self.wrong += 1

    def add_ingredient_with_state(self, ing_state):
        name = ing_state["name"]
        if name == "肉片":
            if ing_state["cooked"]:
                self.stack.append(name)
                self.ingredient_states[name] = ing_state
                self.feedback = "肉片添加成功！"
            else:
                self.feedback = "使用了不合格的肉片！"
                self.wrong += 1

    def check_order(self):
        patty_error = False
        for idx, ing_name in enumerate(self.stack):
            if ing_name == "肉片":
                ing_state = self.ingredient_states.get(ing_name, {})
                if not ing_state.get("cooked", False):
                    patty_error = True
                    break
        
        if patty_error:
            self.feedback = "订单包含未煎熟的肉片！"
            self.wrong += 1
            self.customer.state = "angry"
            self.reset_burger()
            self.order = generate_random_order(self.level_num)
            return False
        
        is_correct, feedback = check_burger_matches_order(self.stack, self.order)
        self.feedback = feedback

        if is_correct:
            self.score += 10
            self.wait_time = self.wait_max
            self.customer.state = "happy"
            self.reset_burger()
            self.order = generate_random_order(self.level_num)
            return True
        else:
            self.wrong += 1
            self.customer.state = "angry"
            self.reset_burger()
            self.order = generate_random_order(self.level_num)
            return False

    def reset_burger(self):
        self.stack.clear()
        self.ingredient_states.clear()
        self.burger_x = C.SCREEN_W // 2
        self.burger_y = C.SCREEN_H - 120
        self.dragging = False

    def is_win(self):
        return self.score >= self.config["target_score"]

    def is_lose(self):
        if self.level_num == 1:
            return False
        elif self.level_num == 2:
            return self.time_left <= 0
        else:
            return self.wrong >= self.max_wrong

    # ===================== 拖拽开始 =====================
    def start_drag(self, mx, my):
        if not self.stack:
            return
        layer_h = 30
        for i, ing in enumerate(self.stack):
            iy = self.burger_y - i * layer_h
            if abs(mx - self.burger_x) < 25 and abs(my - iy) < 15:
                self.dragging = True
                self.dragging_index = i
                break

    # ===================== 拖拽结束 + 判断垃圾桶 =====================
    def end_drag(self, mx, my):
        if not self.dragging:
            return

        # 判断是否扔进垃圾桶
        in_trash = (
            self.trash_x <= mx <= self.trash_x + self.trash_w and
            self.trash_y <= my <= self.trash_y + self.trash_h
        )

        if in_trash and 0 <= self.dragging_index < len(self.stack):
            self.stack.pop(self.dragging_index)
            self.feedback = "已丢弃食材"

        self.dragging = False
        self.dragging_index = -1