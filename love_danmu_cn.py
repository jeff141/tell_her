# -*- coding: utf-8 -*-
"""
@author: 一坨肉
@contact: 1561074588@qq.com
@file: love_danmu_cn.py
@time: 2025/12/07 19:00
@desc: 表白弹幕程序
"""

import tkinter as tk
import random
import os
import pygame.mixer

RUNNING = True


def load_messages_from_file():
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        dm_file_path = os.path.join(current_dir, "dm.txt")
        if os.path.exists(dm_file_path):
            with open(dm_file_path, 'r', encoding='utf-8') as f:
                messages = [line.strip() for line in f if line.strip()]
                if messages:
                    return messages
        else:
            print("未找到dm.txt文件，使用默认弹幕内容")
    except Exception as e:
        print(f"读取dm.txt文件失败: {e}")

    return [
        "我喜欢你很久了",
        "我喜欢你",
        "和我在一起吧",
        "天青色等烟雨，而我在等你"
    ]


MESSAGES = load_messages_from_file()

RAINBOW_COLORS = [
    '#EF424C', '#EC5D10', '#B7C8CB', '#9ACB34', '#285BD4', '#E3A6AE', '#F9527A',
    '#FF6F61', '#6ECEDA', '#FFD166', '#06D6A0', '#118AB2', '#073B4C'
]


class WarningWindow:
    def __init__(self, root):
        global RUNNING
        self.root = root
        self.window = tk.Toplevel(root)
        self.window.overrideredirect(True)

        main_frame = tk.Frame(self.window, bg='black', padx=10, pady=10)
        main_frame.pack()

        message = "💕 表白进行中！请仔细阅读！😊"
        label = tk.Label(
            main_frame,
            text=message,
            bg='black',
            fg='yellow',
            pady=10,
            font=("Microsoft YaHei", 18, "bold")
        )
        label.pack()

        close_button = tk.Button(
            main_frame,
            text="点击这里关闭程序",
            command=self.close_program,
            bg='#EF424C',
            fg='white',
            activebackground='darkred',
            activeforeground='white',
            font=("Microsoft YaHei", 16, "bold"),
            relief=tk.RAISED,
            bd=5
        )
        close_button.pack(pady=10)

        self.window.attributes('-topmost', True)
        self.window.update_idletasks()

        screen_w = self.window.winfo_screenwidth()
        screen_h = self.window.winfo_screenheight()
        w = self.window.winfo_width()
        h = self.window.winfo_height()
        x = screen_w - w - 20
        y = screen_h - h - 50
        self.window.geometry(f'+{x}+{y}')

    def close_program(self):
        global RUNNING
        print("\n通过按钮操作，程序即将安全终止...")
        RUNNING = False
        stop_audio()
        self.root.quit()


class DanmuWindow:
    def __init__(self, root, screen_width, screen_height):
        self.root = root
        self.screen_width = screen_width
        self.screen_height = screen_height

        self.window = tk.Toplevel(root)
        self.window.overrideredirect(True)
        self.window.attributes('-topmost', True)

        # 使用魔术色实现透明（Windows only）
        TRANSPARENT_COLOR = '#000001'
        self.window.configure(bg=TRANSPARENT_COLOR)
        try:
            # Windows 支持 -transparentcolor
            self.window.wm_attributes('-transparentcolor', TRANSPARENT_COLOR)
        except tk.TclError:
            # 非 Windows 回退方案
            self.window.configure(bg='black')
            self.window.attributes('-alpha', 0.7)

        message = random.choice(MESSAGES)
        text_color = random.choice(RAINBOW_COLORS)
        font_size = random.randint(18, 36)

        label = tk.Label(
            self.window,
            text=message,
            bg=TRANSPARENT_COLOR,
            fg=text_color,
            padx=12,
            pady=6,
            font=("Microsoft YaHei", font_size, "bold")
        )
        label.pack()

        self.window.update_idletasks()
        self.width = self.window.winfo_width()
        self.speed = random.randint(2, 7)
        self.y = random.randint(0, screen_height - self.window.winfo_height())
        self.x = screen_width + 10
        self.window.geometry(f'+{self.x}+{self.y}')
        self.move()

    def move(self):
        try:
            self.x -= self.speed
            self.window.geometry(f'+{self.x}+{self.y}')
            if self.x + self.width <= 0:
                self.window.destroy()
                return
            # noinspection PyTypeChecker
            self.window.after(50, self.move)
        except tk.TclError:
            pass


def create_danmu_loop(root, screen_w, screen_h):
    global RUNNING
    if not RUNNING:
        return
    try:
        DanmuWindow(root, screen_w, screen_h)
        delay = random.randint(300, 1200)
        root.after(delay, create_danmu_loop, root, screen_w, screen_h)
    except tk.TclError:
        pass


def init_audio():
    try:
        pygame.mixer.init()
        current_dir = os.path.dirname(os.path.abspath(__file__))
        bgm_path = os.path.join(current_dir, "bgm.mp3")
        if os.path.exists(bgm_path):
            pygame.mixer.music.load(bgm_path)
            pygame.mixer.music.play(-1)
            return True
        else:
            print("未找到背景音乐文件 bgm.mp3")
            return False
    except Exception as e:
        print(f"音频初始化失败: {e}")
        return False


def stop_audio():
    try:
        pygame.mixer.music.stop()
        pygame.mixer.quit()
    except pygame.error:
        pass


def main():
    root = tk.Tk()
    root.withdraw()

    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()

    audio_playing = init_audio()
    WarningWindow(root)
    create_danmu_loop(root, screen_w, screen_h)

    try:
        root.mainloop()
    except (tk.TclError, RuntimeError):
        pass

    if audio_playing:
        stop_audio()

    print("程序已安全退出。")
    try:
        root.destroy()
    except Exception as e:
        print(f"程序已安全退出，但出现错误: {e}")
        pass


if __name__ == "__main__":
    main()