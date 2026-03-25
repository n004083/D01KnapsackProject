# src/visualization.py
import matplotlib.pyplot as plt

# 配置中文显示（解决乱码问题）
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False


def plot_scatter(item_sets):
    """
    绘制D{0-1}KP物品重量-价值散点图
    1. 放大画布尺寸；2. 增大散点；3. tight_layout自动调整布局
    :param item_sets: 项集列表，格式[[(w1,v1),(w2,v2),(w3,v3)], ...]
    """

    weights = []
    values = []
    # 提取所有物品的重量和价值
    for item_set in item_sets:
        for w, v in item_set:
            weights.append(w)
            values.append(v)

    # 绘制散点图（优化显示，避免标注不全）
    plt.figure(figsize=(12, 7))  # 放大画布
    plt.scatter(weights, values, alpha=0.6, c='blue', s=20)  # 增大散点尺寸
    plt.xlabel("重量", fontsize=12)
    plt.ylabel("价值", fontsize=12)
    plt.title("D{0-1}KP物品重量-价值散点图", fontsize=14)
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()  # 自动调整布局，避免标注截断
    plt.show()