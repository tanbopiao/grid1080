# Grid1080 (天基时空网格)

[中文](README.md) | English

[Taixuan Sequence] Grid1080 - 1080-unit celestial baseline spacetime grid

## Naming semantics and engineering mapping

| Dao-tradition semantics | Engineering semantics |
| --- | --- |
| Number of the celestial circle (周天之数) | 36 columns × 30 rows, exactly 1,080 cells, total constant |
| Cell placement (落格) | Coordinate → cell id, row-major deterministic numbering; the same coordinate always yields the same id |
| Beyond the grid (格外之地) | Out-of-range coordinates are rejected on placement and made visible — no wrapping, no silent truncation |
| Cell-center restoration (格心还原) | Cell id → cell-center coordinate, consistent round-trip with placement; the whole grid never drifts |
| Eight-direction rollout (八方推演) | Eight-neighborhood cell ids; boundary clipping of out-of-grid directions, never past the celestial circle |
| Wrong cell made visible (错格现形) | `verify` re-checks coordinate–id agreement; a wrong cell is reported on the spot |

## Quick start

```python
from grid1080 import cell_id, cell_center, neighbors, verify

cid = cell_id(17, 11)            # placement: 647
cx, cy = cell_center(cid)        # cell center: (17.5, 11.5)
assert cell_id(int(cx), int(cy)) == cid  # round-trip consistency
assert len(neighbors(cid)) == 8  # eight-direction rollout
verify(cid, 17, 11)              # recheck; a wrong cell raises Grid1080Error
```

Command line:

```bash
python3 grid1080_cli.py self   # six-assertion self-check
python3 grid1080_cli.py demo   # placement-addressing demo
```

## The six-piece set

- `grid1080.py`: core operators (`Grid1080Error` / `cell_id` / `col_row` / `cell_center` / `neighbors` / `verify`)
- `test_grid1080.py`: 16 unit tests
- `grid1080_cli.py`: self check (6 assertions) + demo
- `examples/demo.py`: standalone, self-contained demo
- `tests/regression.md`: regression anchors (R1–R3)
- `README.md`: this file

## Preservation value and utilization plan

- **Preservation value**: the dread of spatial partitioning is "the same coordinate maps to different cells in different hands" — float boundaries, wrapping ambiguity, and silent out-of-range truncation all let a spatial index drift quietly out of true. The celestial grid uses integer coordinates + row-major deterministic numbering: placement, restoration and rollout are all deterministically computable, with full assertions backing round-trip consistency and bounded neighborhoods.
- **Utilization plan**: same register as the Taixuan mathematical canon — taixuan governs semantics, grid1080 governs space. Spatial data across the system (device locations, dataset geographic distribution, hub service topology) can be addressed uniformly by cell placement; the cell id is the primary key, cross-system reconciliation compares only integer ids, eliminating the false differences of float coordinate comparison.

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">Huodou Cloud AIOS · Website</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">More works · Portal navigation</a>
</p>

<p align="center"><sub>Portal links auto-appended · append-only · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->
