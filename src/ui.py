import tkinter as tk
from tkinter import filedialog, messagebox

# 导入模块
from data_handler import read_d01kp_data
from solvers import KnapsackSolver
from visualization import plot_scatter
from src.file_exporter import export_to_txt, export_to_excel  # Excel导出已导入

# 常量
DEFAULT_CAPACITY = 61500
UI_TITLE = "D{0-1}KP动态规划求解系统"
UI_SIZE = "1000x600"  # 加宽放所有按钮

class KnapsackUI:
    def __init__(self, root):
        self.root = root
        self.root.title(UI_TITLE)
        self.root.geometry(UI_SIZE)

        self.file_path = ""
        self.item_sets = None
        self.solver = None

        self._create_widgets()

    def _create_widgets(self):
        # 文件选择区
        frame_file = tk.Frame(self.root, padx=10, pady=10)
        frame_file.pack(fill=tk.X)

        tk.Label(frame_file, text="数据集文件：").grid(row=0, column=0, sticky=tk.W)
        self.label_file = tk.Label(frame_file, text="未选择文件", fg="gray")
        self.label_file.grid(row=0, column=1, sticky=tk.W, padx=5)

        # 按钮
        tk.Button(frame_file, text="选择文件", command=self._select_file).grid(row=0, column=2, padx=5)
        tk.Button(frame_file, text="读取数据", command=self._read_data).grid(row=0, column=3, padx=5)
        tk.Button(frame_file, text="绘制散点图", command=self._plot_scatter).grid(row=0, column=4, padx=5)
        tk.Button(frame_file, text="求解最优解", command=self._solve_knapsack).grid(row=0, column=5, padx=5)
        tk.Button(frame_file, text="导出TXT", command=self._export_txt).grid(row=0, column=6, padx=5)
        tk.Button(frame_file, text="导出Excel", command=self._export_excel).grid(row=0, column=7, padx=5)  # Excel按钮已存在

        # 容量输入
        frame_capacity = tk.Frame(self.root, padx=10, pady=10)
        frame_capacity.pack(fill=tk.X)
        tk.Label(frame_capacity, text="背包容量：").grid(row=0, column=0, sticky=tk.W)
        self.entry_capacity = tk.Entry(frame_capacity, width=20)
        self.entry_capacity.grid(row=0, column=1, padx=5)
        self.entry_capacity.insert(0, DEFAULT_CAPACITY)

        # 结果显示
        frame_result = tk.Frame(self.root, padx=10, pady=10)
        frame_result.pack(fill=tk.BOTH, expand=True)
        tk.Label(frame_result, text="求解结果：").grid(row=0, column=0, sticky=tk.W)
        self.text_result = tk.Text(frame_result, width=110, height=25)
        self.text_result.grid(row=1, column=0, columnspan=5, pady=5)

    # ==================== 功能函数 ====================
    def _select_file(self):
        file_path = filedialog.askopenfilename(
            title="选择D{0-1}KP数据集",
            filetypes=[("文本文件", "*.txt"), ("所有文件", "*.*")]
        )
        if file_path:
            self.file_path = file_path
            self.label_file.config(text=file_path.split("/")[-1] if "/" in file_path else file_path.split("\\")[-1])

    def _read_data(self):
        if not self.file_path:
            messagebox.showwarning("警告", "请先选择文件！")
            return
        try:
            self.item_sets = read_d01kp_data(self.file_path)
            self.text_result.insert(tk.END, f"✅ 数据读取成功 | 项集数量：{len(self.item_sets)}\n")
            self.text_result.see(tk.END)
        except Exception as e:
            messagebox.showerror("错误", f"读取失败：{str(e)}")

    def _plot_scatter(self):
        if not self.item_sets:
            messagebox.showwarning("警告", "请先读取数据！")
            return
        plot_scatter(self.item_sets)

    def _solve_knapsack(self):
        if not self.item_sets:
            messagebox.showwarning("警告", "请先读取数据！")
            return
        try:
            capacity = int(self.entry_capacity.get())
        except:
            messagebox.showerror("错误", "容量必须是整数！")
            return

        self.solver = KnapsackSolver(self.item_sets, capacity)
        self.solver.solve()

        self.text_result.insert(tk.END, "\n===== 求解完成 =====\n")
        self.text_result.insert(tk.END, f"最优价值：{self.solver.optimal_value}\n")
        self.text_result.insert(tk.END, f"耗时：{self.solver.solve_time:.4f}s\n")
        self.text_result.insert(tk.END, f"选中物品数：{len(self.solver.selected_items)}\n")
        self.text_result.insert(tk.END, "====================\n")
        self.text_result.see(tk.END)

    # ==================== 导出TXT ====================
    def _export_txt(self):
        if not hasattr(self, 'solver') or self.solver.optimal_value == 0:
            messagebox.showwarning("警告", "请先求解最优解！")
            return
        file_path = filedialog.asksaveasfilename(
            title="导出TXT结果",
            defaultextension=".txt",
            filetypes=[("文本文件", "*.txt")]
        )
        if file_path:
            result = {
                "max_val": self.solver.optimal_value,
                "time": self.solver.solve_time,
                "items": self.solver.selected_items
            }
            if export_to_txt(result, file_path):
                messagebox.showinfo("成功", "TXT文件导出成功！")
            else:
                messagebox.showerror("错误", "TXT文件导出失败！")

    # ==================== 导出Excel ====================
    def _export_excel(self):
        if not hasattr(self, 'solver') or self.solver.optimal_value == 0:
            messagebox.showwarning("警告", "请先求解最优解！")
            return
        file_path = filedialog.asksaveasfilename(
            title="导出Excel结果",
            defaultextension=".xlsx",
            filetypes=[("Excel文件", "*.xlsx")]
        )
        if file_path:
            result = {
                "max_val": self.solver.optimal_value,
                "time": self.solver.solve_time,
                "items": self.solver.selected_items
            }
            if export_to_excel(result, file_path):
                messagebox.showinfo("成功", "Excel文件导出成功！")
            else:
                messagebox.showerror("错误", "Excel文件导出失败！")

# 启动
if __name__ == "__main__":
    root = tk.Tk()
    app = KnapsackUI(root)
    root.mainloop()