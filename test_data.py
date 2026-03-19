# test_data.py
from src.data_handler import read_d01kp_data
item_sets = read_d01kp_data("data/idkp1-10.txt")  # 替换为你的数据集路径
print(f"测试结果：项集数量={len(item_sets)}" if item_sets else "读取失败")
# test_data.py 新增
from src.solvers import KnapsackSolver
if item_sets:
    solver = KnapsackSolver(item_sets, 61500)  # 背包容量61500
    solver.solve()
# test_data.py 新增
from src.visualization import plot_scatter
if item_sets:
    plot_scatter(item_sets)
# test_data.py 新增
from src.data_handler import sort_by_item3_ratio
if item_sets:
    sorted_items = sort_by_item3_ratio(item_sets)