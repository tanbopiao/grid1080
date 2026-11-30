# grid1080 回归锚

本文件记录天基时空网格（1080 单元确定性空间划分）的三条回归底线。每次改动核心算子后，除单元测试全绿外，须逐条确认以下回归场景不破。

## R1 格外之地：越界不静默

**底线**：越界坐标（列出 0–35、行出 0–29）与非整数坐标，`cell_id` 必须抛 `Grid1080Error` 现形，绝不环绕、截断或静默钳制。
**背景**：环绕会让「格外」伪装成「对侧」，静默钳制会把越界点堆到边界格——两种都会让空间索引无声错位。
**回归校验**：`test_grid1080.TestCellId.test_out_of_grid_surfaced / test_non_int_rejected`；`grid1080_cli.py self` 断言3。

## R2 全格往返：格号与格心不漂移

**底线**：1080 格逐格 `cell_center` 后复落格必得原格号，全量断言无一例外。
**背景**：格心是格号的唯一还原通道——任何一格往返漂移，格号寻址即不可信。
**回归校验**：`test_grid1080.TestCenterAndRoundtrip.test_roundtrip_all_cells`；`grid1080_cli.py self` 断言4。

## R3 邻域不越界与错格现形

**底线**：边界之格的八邻域推演必须裁剪出界方向，全格邻域均在 0–1079；`verify` 对错格（坐标实落他格）必须当场现形，绝不静默放行。
**背景**：邻域越界会产生幽灵格号，错格放行会让落格与复核两套口径分叉。
**回归校验**：`test_grid1080.TestNeighbors.test_no_out_of_grid`；`TestVerify.test_wrong_cell_surfaced / test_verify_out_of_grid`；`grid1080_cli.py self` 断言5/6。
