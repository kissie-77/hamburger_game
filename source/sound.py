import pygame
from . import setup

class SoundManager:
    def __init__(self):
        self.bgm_volume = 0.5
        self.sfx_volume = 0.7
        self.current_bgm = None

    def _play_bgm(self, track_name):
        try:
            bgm = setup.SOUNDS[track_name]
        except KeyError:
            print(f"警告：未找到背景音乐 {track_name}")
            return

        if self.current_bgm == bgm:
            return

        self.stop_bgm()
        self.current_bgm = bgm
        self.current_bgm.set_volume(self.bgm_volume)
        self.current_bgm.play(-1)

    def play_menu_music(self):
        self._play_bgm('bgm')

    def play_game_music(self):
        self._play_bgm('bgm')

    def stop_bgm(self):
        if self.current_bgm:
            self.current_bgm.stop()
            self.current_bgm = None

    def set_bgm_volume(self, volume):
        self.bgm_volume = max(0.0, min(1.0, volume))
        if self.current_bgm:
            self.current_bgm.set_volume(self.bgm_volume)

    def set_sfx_volume(self, volume):
        self.sfx_volume = max(0.0, min(1.0, volume))

    def play_sfx(self, sfx_name):
        try:
            sfx = setup.SOUNDS[sfx_name]
        except KeyError:
            print(f"警告：未找到音效 {sfx_name}")
            return
        sfx.set_volume(self.sfx_volume)
        sfx.stop()
        sfx.play()

    def auto_play_for_state(self, current_state_name):
        if current_state_name == "MainMenu":
            self.play_menu_music()
        elif current_state_name == "Level":
            self.play_game_music()
        else:
            self.stop_bgm()

# 全局唯一实例
sound = SoundManager()