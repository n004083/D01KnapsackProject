# src/solvers.py
import time
import numpy as np

class KnapsackSolver:
    """
    D{0-1}KP动态规划求解器（优化版）
    特性：一维DP数组+轻量回溯，降低时间/内存开销
    """
    def __init__(self, item_sets, max_weight):
        self.item_sets = item_sets          # 项集列表
        self.max_weight = max_weight        # 背包最大容量
        self.optimal_value = 0              # 最优价值
        self.selected_items = []            # 选中物品：[(项集索引, 物品索引, 重量, 价值), ...]
        self.solve_time = 0                 # 求解耗时（秒）

    def solve(self):
        """
        核心求解逻辑：动态规划+回溯，适配D{0-1}KP项集规则（每项集最多选1个）
        """
        start_time = time.time()
        n = len(self.item_sets)
        max_w = self.max_weight

        # 一维DP数组：dp[w]表示载重w时的最大价值（空间优化）
        dp = np.zeros(max_w + 1, dtype=np.int32)
        # 轻量回溯数组：记录每个容量的选择（项集索引, 物品索引, 前驱重量）
        choice = [(-1, -1, -1)] * (max_w + 1)

        # 核心DP循环（适配D{0-1}KP项集规则）
        for i in range(n):
            item_set = self.item_sets[i]
            # 逆序遍历容量：避免重复选择同一物品
            for w in range(max_w, -1, -1):
                current_val = dp[w]
                # 遍历项集内3个物品，选择最优解
                for idx, (weight, value) in enumerate(item_set):
                    if weight <= w:
                        prev_w = w - weight
                        new_val = dp[prev_w] + value
                        if new_val > current_val:
                            current_val = new_val
                            dp[w] = new_val
                            choice[w] = (i, idx, prev_w)

        # 回溯找选中物品
        self.optimal_value = dp[max_w]
        current_w = max_w
        while True:
            set_idx, item_idx, prev_w = choice[current_w]
            if set_idx == -1:
                break
            w, v = self.item_sets[set_idx][item_idx]
            self.selected_items.append((set_idx, item_idx, w, v))
            current_w = prev_w
        self.selected_items.reverse()

        # 计算耗时
        self.solve_time = time.time() - start_time
        print(f"✅ 求解完成：最优价值={self.optimal_value}，耗时={self.solve_time:.4f}s")