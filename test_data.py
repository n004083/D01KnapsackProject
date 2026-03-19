# 在项目根目录创建test_data.py
from src.data_handler import read_d01kp_data
item_sets = read_d01kp_data("data/idkp1-10.txt")
print(f"项集数量：{len(item_sets)}" if item_sets else "读取失败")