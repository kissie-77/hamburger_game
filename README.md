# Hamburger Game 🍔

一款基于 Pygame 的汉堡制作经营小游戏。玩家需要根据顾客订单，拖动食材搭建汉堡，完成订单获得分数，逐步解锁后续关卡。

## 游戏特色

- **订单系统**：随机生成顾客订单，每单包含指定食材组合
- **食材拖动**：鼠标拖动食材到搭建区域，自由组装汉堡
- **煎锅功能**：支持食材煎制加工
- **关卡系统**：完成订单解锁后续关卡，难度递增
- **顾客反馈**：根据汉堡完成度给予评价和得分
- **自适应窗口**：支持窗口缩放，画面字体自动适配

## 项目结构

```
hamburger_game/
├── main.py                 # 游戏入口
├── source/                 # 源代码（MVC 架构）
│   ├── tools.py            # 工具模块（资源加载、游戏主循环）
│   ├── setup.py            # 初始化 Pygame、加载全局资源
│   ├── constants.py        # 常量定义
│   ├── cursor.py           # 鼠标光标
│   ├── sound.py            # 音效管理
│   ├── game_logic.py       # 游戏核心逻辑
│   ├── states/             # 游戏状态（菜单、游戏、结算等）
│   ├── components/         # UI 组件
│   ├── data/               # 数据文件
│   └── util/               # 工具函数
├── resources/              # 资源文件
│   ├── graphics/           # 图片素材
│   └── music/              # 音乐音效
└── read.txt                # 开发日志
```

## 运行方式

```bash
# 安装依赖
pip install pygame

# 启动游戏
python main.py
```

## 开发日志

开发过程中的记录与心得见 [read.txt](read.txt)

## 技术栈

- Python 3
- Pygame
- MVC 架构设计
