import json
import os

class SaveSystem:
    def __init__(self):
        # 存档文件路径
        self.save_file = os.path.join(os.path.dirname(__file__), "..", "data", "save_data.json")
        # 确保存档目录存在
        os.makedirs(os.path.dirname(self.save_file), exist_ok=True)
        # 初始化存档数据
        self.data = self.load_save()
    
    def load_save(self):
        """加载存档数据"""
        try:
            if os.path.exists(self.save_file):
                with open(self.save_file, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception as e:
            print(f"加载存档失败: {e}")
        # 默认存档数据
        return {
            "high_score": 0
        }
    
    def save_data(self):
        """保存存档数据"""
        try:
            with open(self.save_file, "w", encoding="utf-8") as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            print(f"保存存档失败: {e}")
    
    def get_high_score(self):
        """获取最高分"""
        return self.data.get("high_score", 0)
    
    def update_high_score(self, score):
        """更新最高分"""
        current_high = self.get_high_score()
        if score > current_high:
            self.data["high_score"] = score
            self.save_data()
            return True  # 返回是否创造了新纪录
        return False
