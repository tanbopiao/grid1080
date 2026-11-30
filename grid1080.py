# -*- coding: utf-8 -*-
"""grid1080 · 天基时空网格 —— 1080 单元确定性空间划分

[Taixuan Sequence] Grid1080 - 1080-unit celestial baseline spacetime grid

周天既定，格分一千零八十：36 列 × 30 行，每格有确定编号，坐标落格、
格心还原、邻域推演全部确定性可算——同一坐标无论何人何时落格，必得同一格号；
格号与格心往返不漂移；边界之格推邻域不越周天。格之外地，当场现形。

定名语义：
- 落格 locate：坐标 → 格号（确定性，格外之地拒绝）；
- 格心 center：格号 → 格心坐标（与落格往返一致）；
- 邻域 neighbors：八邻域格号，边界裁剪不越周天；
- 复核 verify：格号与坐标相符性复核，错格现形。
"""

__version__ = "0.1.0"

COLS = 36
ROWS = 30
N = COLS * ROWS  # 1080


class Grid1080Error(Exception):
    """天基网格之误：格外之地、错格复核失守，皆由此报。"""


def cell_id(x, y):
    """坐标 → 格号。x 为列（0–35），y 为行（0–29），越界即格外之地。"""
    if not isinstance(x, int) or not isinstance(y, int):
        raise Grid1080Error("落格须为整数坐标")
    if not (0 <= x < COLS and 0 <= y < ROWS):
        raise Grid1080Error(f"格外之地：坐标 ({x},{y}) 不在一千零八十格之内")
    return y * COLS + x


def col_row(cid):
    """格号 → 列行。格号越界即非周天之格。"""
    if not isinstance(cid, int) or not (0 <= cid < N):
        raise Grid1080Error(f"非周天之格：格号 {cid} 不在 0–{N - 1}")
    return cid % COLS, cid // COLS


def cell_center(cid):
    """格号 → 格心坐标（列+0.5，行+0.5）。与落格往返一致。"""
    c, r = col_row(cid)
    return (c + 0.5, r + 0.5)


def neighbors(cid):
    """格号 → 八邻域格号（升序）。边界之格裁剪出界方向，不越周天。"""
    c, r = col_row(cid)
    out = []
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nc, nr = c + dc, r + dr
            if 0 <= nc < COLS and 0 <= nr < ROWS:
                out.append(nr * COLS + nc)
    return sorted(out)


def verify(cid, x, y):
    """复核：坐标 (x,y) 是否确落在格 cid 之内。

    落格所得格号与待验格号相符、且格心往返一致，方为保合；
    错格当场现形。
    """
    actual = cell_id(x, y)
    if actual != cid:
        raise Grid1080Error(f"错格现形：坐标 ({x},{y}) 实落格 {actual}，非格 {cid}")
    cx, cy = cell_center(cid)
    if cell_id(int(cx), int(cy)) != cid:
        raise Grid1080Error(f"格心往返失守：格 {cid} 心 ({cx},{cy}) 复落他格")
    return True
