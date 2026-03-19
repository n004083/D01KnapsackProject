def read_d01kp_data(file_path):
    """读取IDKP数据集，兼容逗号/空格分隔、无描述文字格式"""
    try:
        profits = []
        weights = []
        data_stage = 0  # 0=未开始，1=读价值，2=读重量
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip().replace(',', ' ').rstrip(' ')
                try:
                    nums = [int(num) for num in line.split() if num.strip()]
                except ValueError:
                    nums = []
                if nums:
                    if data_stage == 0:
                        profits = nums
                        data_stage = 1
                    elif data_stage == 1:
                        weights = nums
                        break
        # 数据校验+项集分组
        if len(profits) != len(weights) or len(profits) % 3 != 0:
            return None
        item_sets = []
        for i in range(0, len(profits), 3):
            item_sets.append([(weights[i], profits[i]), (weights[i+1], profits[i+1]), (weights[i+2], profits[i+2])])
        return item_sets
    except Exception as e:
        print(f"读取失败：{e}")
        return None


# src/data_handler.py 新增
def sort_by_item3_ratio(item_sets):
    """
    按项集第三项的价值/重量比进行非递增排序（D{0-1}KP核心排序规则）
    :param item_sets: 原始项集列表
    :return: 排序后的项集列表
    """

    def get_ratio(item_set):
        """计算单个项集第三项的价值/重量比"""
        w3, v3 = item_set[2]  # 第三项为索引2
        return v3 / w3 if w3 != 0 else 0  # 避免除零错误

    # 按比值降序排序
    sorted_item_sets = sorted(item_sets, key=get_ratio, reverse=True)
    print(f"✅ 排序完成：前3项集第三项比值={[get_ratio(s) for s in sorted_item_sets[:3]]}")
    return sorted_item_sets