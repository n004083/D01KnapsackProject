# D{0-1}KP 动态规划求解系统
基于动态规划算法实现 D{0-1}KP 背包问题求解，包含数据读取、可视化、排序、最优解求解、结果导出（TXT/Excel）及完整图形化界面。

## 一、项目功能
1. 读取 IDKP 标准数据集
2. 绘制重量-价值散点图
3. 按项集第三项价值/重量比降序排序
4. 动态规划求解最优价值
5. 导出结果到 TXT / Excel（多 Sheet）
6. 友好 GUI 用户界面

## 二、开发环境
Python 3.8+
依赖库：numpy, matplotlib, pandas, openpyxl, tkinter

## 三、PSP 表格
| PSP 阶段 | 预估时间 | 实际时间 | 差异说明 |
| --- | --- | --- | --- |
| 需求分析 | 30min | 25min | 接近 |
| 功能设计 | 40min | 50min | 略超 |
| 代码规范制定 | 20min | 15min | 接近 |
| 数据读取开发 | 30min | 35min | 略超 |
| 动态规划开发 | 60min | 120min | 超很多（调试耗时） |
| UI 开发 | 60min | 70min | 略超 |
| 导出功能 | 40min | 35min | 接近 |
| 测试与修复 | 40min | 60min | 超 |
| 文档撰写 | 30min | 40min | 超 |
| **总计** | **5h30m** | **8h10m** | **+2h40m** |

## 四、项目结构
├── src/             # 源代码目录
│   ├── data_handler.py
│   ├── solvers.py
│   ├── visualization.py
│   ├── file_exporter.py
│   └── ui.py
├── data/            # 数据集
├── README.md
└── .gitignore