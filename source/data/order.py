import random

def generate_random_order(level_num):
    """
    按关卡生成随机订单
    返回格式：[ ("tomato", 1), ("patty", 2), ... ]
    """
    ingredients = ["tomato", "onion", "lettuce", "cucumber", "pickle", "patty", "Ketchup"]

    if level_num == 1:
        n = random.randint(2, 3)
        max_qty = 1
    elif level_num == 2:
        n = random.randint(3, 4)
        max_qty = 2
    else:
        n = random.randint(4, 5)
        max_qty = 3

    chosen = random.sample(ingredients, n)
    order = [(ing, random.randint(1, max_qty)) for ing in chosen]
    return order

# 新增：订单判定核心函数（匹配你的操作习惯）
def check_burger_matches_order(burger_stack, order):
    """
    判定汉堡是否符合订单要求
    :param burger_stack: 玩家堆叠的汉堡列表（如 ["bread_b", "patty", "cucumber", "cucumber", "bread_t"]）
    :param order: 订单列表（如 [("cucumber",1), ("cucumber",1), ("patty",1)]）
    :return: (是否正确, 错误提示)
    """
    # 1. 基础校验：必须包含汉堡底和汉堡顶
    if "面包底" not in burger_stack or "面包顶" not in burger_stack:
        return False, "缺少汉堡底/汉堡顶！"
    if burger_stack.index("面包底") != 0:
        return False, "汉堡底必须在最下层！"
    if burger_stack.index("面包顶") != len(burger_stack)-1:
        return False, "汉堡顶必须在最上层！"
    if len(burger_stack) < 3:
        return False, "汉堡层数不够（至少需要底+1食材+顶）！"

    # 2. 提取中间的食材层（去掉底和顶）
    food_layers = burger_stack[1:-1]  # 例：["patty", "cucumber", "cucumber"]

    # 3. 展开订单为需要的食材列表（例：[("cucumber",2), ("patty",1)] → ["cucumber", "cucumber", "patty"]）
    required_food = []
    for ing, qty in order:
        required_food.extend([ing] * qty)

    # 4. 核心匹配：食材层反转（匹配订单从上到下=汉堡从顶到下）
    reversed_food_layers = food_layers[::-1]  # 例：["cucumber", "cucumber", "patty"]

    # 5. 校验数量和顺序
    if len(reversed_food_layers) != len(required_food):
        return False, f"食材数量不对！需要{len(required_food)}个，实际{len(reversed_food_layers)}个"
    for i in range(len(reversed_food_layers)):
        # 映射食材中文名到订单英文名（适配你的INGREDIENT_MAP）
        food_map = {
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
        reversed_food = food_map.get(reversed_food_layers[i], reversed_food_layers[i])
        if reversed_food != required_food[i]:
            return False, f"第{i+1}个食材错误！需要{required_food[i]}，实际{reversed_food_layers[i]}"

    return True, "正确！+10分"