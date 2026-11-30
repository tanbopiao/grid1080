# -*- coding: utf-8 -*-
"""天基网格示例：落格 → 格心 → 复核 → 邻域 → 越界现形。

直接运行：python3 examples/demo.py
"""

import os
import sys

# 路径自举：使本文件可从任意工作目录直接运行
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from grid1080 import Grid1080Error, cell_center, cell_id, neighbors, verify


def main():
    print("== 天基时空网格 · 1080 单元演示 ==\n")

    # 1. 落格确定性
    a = cell_id(17, 11)
    b = cell_id(17, 11)
    print("同坐标两次落格同号：", a == b, f"（格 {a}）")

    # 2. 往返一致
    cx, cy = cell_center(a)
    print("格心：", (cx, cy), "复落原格：", cell_id(int(cx), int(cy)) == a)

    # 3. 复核保合
    print("复核：", "保合" if verify(a, 17, 11) else "失守")

    # 4. 错格现形
    try:
        verify(a, 18, 11)
    except Grid1080Error as e:
        print("错格现形 →", e)

    # 5. 邻域
    print("邻域：", neighbors(a))

    # 6. 越界现形
    try:
        cell_id(36, 0)
    except Grid1080Error as e:
        print("越界现形 →", e)


if __name__ == "__main__":
    main()
