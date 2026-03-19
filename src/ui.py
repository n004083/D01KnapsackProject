# src/ui.py
import tkinter as tk
from tkinter import filedialog, messagebox

# 常量定义（符合代码规范：全大写+下划线）
DEFAULT_CAPACITY = 61500
UI_TITLE = "D{0-1}KP动态规划求解系统"
UI_SIZE = "800x600"

class KnapsackUI:
    """D{0-1}KP求解系统UI主类"""
    def __init__(self, root):
        self.root = root
        self.root.title(UI_TITLE)
        self.root.geometry(UI_SIZE)

        # 全局变量
        self.file_path = ""        # 选中的数据集路径
        self.item_sets = None      # 读取的项集数据
        self.solver = None         # 求解器实例

        # 创建UI组件
        self._create_widgets()

    def _create_widgets(self):
        """创建UI组件（分区域：文件选择+容量输入+结果显示）"""
        # 1. 文件选择区域
        frame_file = tk.Frame(self.root, padx=10, pady=10)
        frame_file.pack(fill=tk.X)
        tk.Label(frame_file, text="数据集文件：").grid(row=0, column=0, sticky=tk.W)
        self.label_file = tk.Label(frame_file, text="未选择文件", fg="gray")
        self.label_file.grid(row=0, column=1, sticky=tk.W, padx=5)
        tk.Button(frame_file, text="选择文件", command=self._select_file).grid(row=0, column=2, padx=5)

        # 2. 背包容量输入区域
        frame_capacity = tk.Frame(self.root, padx=10, pady=10)
        frame_capacity.pack(fill=tk.X)
        tk.Label(frame_capacity, text="背包容量：").grid(row=0, column=0, sticky=tk.W)
        self.entry_capacity = tk.Entry(frame_capacity, width=20)
        self.entry_capacity.grid(row=0, column=1, padx=5)
        self.entry_capacity.insert(0, DEFAULT_CAPACITY)  # 默认值

        # 3. 结果显示区域
        frame_result = tk.Frame(self.root, padx=10, pady=10)
        frame_result.pack(fill=tk.BOTH, expand=True)
        tk.Label(frame_result, text="求解结果：").grid(row=0, column=0, sticky=tk.W)
        self.text_result = tk.Text(frame_result, width=90, height=20)
        self.text_result.grid(row=1, column=0, columnspan=5, pady=5)

    def _select_file(self):
        """选择数据集文件"""
        file_path = filedialog.askopenfilename(
            title="选择D{0-1}KP数据集",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if file_path:
            self.file_path = file_path
            self.label_file.config(text=file_path.split("/")[-1])  # 显示文件名

# 启动UI
if __name__ == "__main__":
    root = tk.Tk()
    app = KnapsackUI(root)
    root.mainloop()