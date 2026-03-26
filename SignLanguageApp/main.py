import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
import os
import sys

class AutoSignApp:
    def __init__(self, root):
        self.root = root
        self.root.title("手语翻译 - 全自动动图版")
        self.root.geometry("500x700")

        # 获取当前文件夹路径
        self.base_path = os.path.dirname(os.path.abspath(__file__)) if not getattr(sys, 'frozen', False) else os.path.dirname(sys.executable)

        # 1. 输入区域
        tk.Label(root, text="请输入词语(如: 你好 / 谢谢 / 再见)", font=("微软雅黑", 12)).pack(pady=10)
        self.entry = tk.Entry(root, font=("微软雅黑", 14))
        self.entry.pack(pady=5)
        self.entry.bind('<Return>', lambda e: self.check_input()) # 绑定回车键

        # 2. 转换按钮
        self.btn = tk.Button(root, text="开始转换", command=self.check_input, bg="#007bff", fg="white", width=15)
        self.btn.pack(pady=10)

        # 3. 状态显示
        self.status_label = tk.Label(root, text="等待输入...", fg="gray")
        self.status_label.pack()

        # 4. 动图显示区域
        self.display_label = tk.Label(root)
        self.display_label.pack(pady=20)

        self.frames = []
        self.delay = 80 
        self.current_frame_idx = 0
        self.cancel_id = None

    def check_input(self):
        text = self.entry.get().strip()
        # 建立词语和文件的对应关系
        dictionary = {
            "你好": "你好.gif",
            "谢谢": "谢谢.gif",
            "再见": "再见.gif"
        }
        
        found = False
        for word, filename in dictionary.items():
            if word in text:
                self.status_label.config(text=f"正在播放：{word}", fg="green")
                self.load_gif(filename)
                found = True
                break
        
        if not found:
            self.status_label.config(text="词库中暂无此词", fg="red")

    def load_gif(self, filename):
        if self.cancel_id:
            self.root.after_cancel(self.cancel_id)

        full_path = os.path.join(self.base_path, filename)
        
        if not os.path.exists(full_path):
            self.status_label.config(text=f"错误: 找不到文件 {filename}", fg="red")
            return

        with Image.open(full_path) as img:
            self.frames = [ImageTk.PhotoImage(frame.copy().convert("RGBA").resize((350, 350))) 
                           for frame in ImageSequence.Iterator(img)]
        
        self.current_frame_idx = 0
        self.animate()

    def animate(self):
        if self.frames:
            self.display_label.config(image=self.frames[self.current_frame_idx])
            self.current_frame_idx = (self.current_frame_idx + 1) % len(self.frames)
            self.cancel_id = self.root.after(self.delay, self.animate)

if __name__ == "__main__":
    root = tk.Tk()
    app = AutoSignApp(root)
    root.mainloop()