# grid1080 · 天基时空网格

[中文](README.md) | English

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
[Taixuan Sequence] Grid1080 - 1080-unit celestial baseline spacetime grid

## 定名语义与工程映射

| 道统语义 | 工程语义 |
| --- | --- |
| 周天之数 | 36 列 × 30 行，恰一千零八十格，总数恒定 |
| 落格 | 坐标 → 格号，行主序确定性编号，同坐标必得同号 |
| 格外之地 | 越界坐标拒绝落格并现形，不做环绕或截断 |
| 格心还原 | 格号 → 格心坐标，与落格往返一致，全格不漂移 |
| 八方推演 | 八邻域格号，边界裁剪出界方向，不越周天 |
| 错格现形 | verify 复核坐标与格号相符性，错格当场报出 |

## 快速开始

```python
from grid1080 import cell_id, cell_center, neighbors, verify

cid = cell_id(17, 11)            # 落格：647
cx, cy = cell_center(cid)        # 格心：(17.5, 11.5)
assert cell_id(int(cx), int(cy)) == cid  # 往返一致
assert len(neighbors(cid)) == 8  # 八方推演
verify(cid, 17, 11)              # 复核保合；错格则 Grid1080Error 现形
```

命令行：

```bash
python3 grid1080_cli.py self   # 六项断言自检
python3 grid1080_cli.py demo   # 落格寻址演示
```

## 六件套

- `grid1080.py`：核心算子（`Grid1080Error` / `cell_id` / `col_row` / `cell_center` / `neighbors` / `verify`）
- `test_grid1080.py`：16 项单元测试
- `grid1080_cli.py`：self 自检（6 断言）＋ demo 演示
- `examples/demo.py`：可独立运行的路径自举示例
- `tests/regression.md`：回归锚（R1–R3）
- `README.md`：本文件

## 保存价值与利用方案

- **保存价值**：空间划分最怕「同一坐标不同人算出不同格」——浮点边界、环绕歧义、越界静默截断都会让空间索引悄悄错位。天基网格用整数坐标＋行主序确定编号，落格、还原、推演全部确定性可算，全格往返与邻域不越界有全量断言背书。
- **利用方案**：与太玄数理谱同谱——taixuan 管语义，grid1080 管空间；体系内空间数据（设备点位、数据集地域分布、中枢服务拓扑图）可统一落格寻址，格号即主键，跨系统对账只比整数格号，消除坐标浮点比对的假差异。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is grid1080?**
grid1080 · 天基时空网格 (grid1080) — python from grid1080 import cell_id, cell_center, neighbors, verify. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.
