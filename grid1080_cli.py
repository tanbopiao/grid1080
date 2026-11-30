# -*- coding: utf-8 -*-
"""grid1080_cli · 天基网格命令行：self 自检 + demo 演示。

用法：
    python3 grid1080_cli.py self   # 六项断言自检
    python3 grid1080_cli.py demo   # 落格寻址演示
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from grid1080 import Grid1080Error, N, cell_center, cell_id, neighbors, verify


def run_self():
    """六项断言：全绿输出 PASS 汇总，任一失守当场现形。"""
    results = []

    # 断言1：周天之数——36×30 恰为一千零八十格
    assert N == 1080, f"周天之数失守: {N}"
    results.append("周天之数 ok")

    # 断言2：落格确定性——同坐标重复落格必得同号
    ids = {cell_id(17, 11) for _ in range(3)}
    assert ids == {cell_id(17, 11)}, "落格确定性失守"
    results.append("落格确定性 ok")

    # 断言3：格外之地拒绝
    try:
        cell_id(36, 0)
        raise AssertionError("格外之地未被拒绝")
    except Grid1080Error:
        results.append("格外之地 ok")

    # 断言4：全格往返——1080 格格心复落原格
    for cid in range(N):
        cx, cy = cell_center(cid)
        assert cell_id(int(cx), int(cy)) == cid, f"往返失守于格 {cid}"
    results.append("全格往返 ok")

    # 断言5：邻域不越界——全格邻域均在周天之内
    for cid in range(N):
        assert all(0 <= nb < N for nb in neighbors(cid)), f"邻域越界于格 {cid}"
    results.append("邻域不越界 ok")

    # 断言6：错格现形
    try:
        verify(cell_id(7, 3), 8, 3)
        raise AssertionError("错格未被现形")
    except Grid1080Error:
        results.append("错格现形 ok")

    for r in results:
        print(f"  [PASS] {r}")
    print("self: 6/6 断言全绿")


def run_demo():
    print("== 天基时空网格 · 1080 单元演示 ==\n")
    x, y = 17, 11
    cid = cell_id(x, y)
    print(f"落格：({x},{y}) → 格 {cid}")
    print(f"格心：{cid} → {cell_center(cid)}")
    print(f"复核：{'保合' if verify(cid, x, y) else '失守'}")
    print(f"邻域：{neighbors(cid)}")
    print("越界落格：")
    try:
        cell_id(40, 40)
    except Grid1080Error as e:
        print("  现形 →", e)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "self"
    if mode == "self":
        run_self()
    elif mode == "demo":
        run_demo()
    else:
        print(__doc__)
        sys.exit(1)
