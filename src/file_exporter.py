# src/file_exporter.py
from openpyxl import Workbook

def export_to_txt(result, file_path):
    """
    导出D{0-1}KP求解结果到TXT文件
    """
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write("=== D{0-1}KP动态规划求解结果 ===\n")
            f.write(f"最优总价值：{result['max_val']}\n")
            f.write(f"求解耗时：{result['time']:.4f} 秒\n")
            f.write("\n选中物品详情：\n")
            f.write("项集索引\t物品索引\t重量\t价值\n")
            for item in result['items']:
                if len(item) == 4:
                    set_idx, item_idx, w, v = item
                    f.write(f"{set_idx + 1}\t\t{item_idx + 1}\t\t{w}\t{v}\n")
                else:
                    f.write(f"{item}\n")
        print(f"✅ TXT导出成功：{file_path}")
        return True
    except Exception as e:
        print(f"❌ TXT导出失败：{str(e)}")
        return False


def export_to_excel(result, file_path):
    """
    导出D{0-1}KP求解结果到 Excel 文件（纯轻量版，零报错）
    """
    try:
        # 创建工作簿
        wb = Workbook()

        # 工作表1：汇总信息
        ws1 = wb.active
        ws1.title = "求解汇总"
        ws1.append(["指标", "数值"])
        ws1.append(["最优总价值", result["max_val"]])
        ws1.append(["求解耗时(秒)", round(result["time"], 4)])
        ws1.append(["选中物品总数", len(result["items"])])

        # 工作表2：物品详情
        ws2 = wb.create_sheet("选中物品")
        ws2.append(["项集索引", "物品索引", "重量", "价值"])

        # 自动适配所有数据格式，不报错
        for item in result["items"]:
            try:
                if len(item) == 4:
                    set_idx, item_idx, w, v = item
                    ws2.append([set_idx+1, item_idx+1, w, v])
                else:
                    ws2.append(item)
            except:
                ws2.append([str(item)])

        # 保存
        wb.save(file_path)
        print(f"✅ Excel导出成功：{file_path}")
        return True

    except Exception as e:
        print(f"❌ Excel导出失败原因：{str(e)}")
        return False