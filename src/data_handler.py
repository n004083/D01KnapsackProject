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