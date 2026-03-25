# src/file_exporter.py
def export_to_txt(result, file_path):
    """
    导出D{0-1}KP求解结果到TXT文件
    :param result: 结果字典，格式{"max_val": 最优价值, "time": 耗时, "items": 选中物品列表}
    :param file_path: 保存路径
    :return: 成功返回True，失败返回False
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write("=== D{0-1}KP动态规划求解结果 ===\n")
            f.write(f"最优总价值：{result['max_val']}\n")
            f.write(f"求解耗时：{result['time']:.4f} 秒\n")
            f.write("\n选中物品详情（项集索引/物品索引从1开始）：\n")
            f.write("项集索引\t物品索引\t重量\t价值\n")
            for set_idx, item_idx, w, v in result['items']:
                f.write(f"{set_idx + 1}\t\t{item_idx + 1}\t\t{w}\t{v}\n")
        print(f"✅ TXT导出成功：{file_path}")
        return True
    except Exception as e:
        print(f"❌ TXT导出失败：{str(e)}")
        return False