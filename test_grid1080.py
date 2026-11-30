# -*- coding: utf-8 -*-
"""grid1080 测试：落格、格心、邻域与复核。"""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import grid1080
from grid1080 import Grid1080Error, N, cell_center, cell_id, col_row, neighbors, verify


class TestCellId(unittest.TestCase):
    def test_total_cells(self):
        self.assertEqual(N, 1080)

    def test_origin_and_last(self):
        self.assertEqual(cell_id(0, 0), 0)
        self.assertEqual(cell_id(35, 29), 1079)

    def test_row_major_layout(self):
        self.assertEqual(cell_id(1, 0), 1)
        self.assertEqual(cell_id(0, 1), 36)

    def test_out_of_grid_surfaced(self):
        with self.assertRaises(Grid1080Error):
            cell_id(36, 0)  # 格外之地，现形
        with self.assertRaises(Grid1080Error):
            cell_id(-1, 5)
        with self.assertRaises(Grid1080Error):
            cell_id(0, 30)

    def test_non_int_rejected(self):
        with self.assertRaises(Grid1080Error):
            cell_id(1.5, 2)


class TestCenterAndRoundtrip(unittest.TestCase):
    def test_center(self):
        self.assertEqual(cell_center(0), (0.5, 0.5))
        self.assertEqual(cell_center(1079), (35.5, 29.5))

    def test_roundtrip_all_cells(self):
        for cid in range(N):
            cx, cy = cell_center(cid)
            self.assertEqual(cell_id(int(cx), int(cy)), cid)

    def test_col_row(self):
        self.assertEqual(col_row(0), (0, 0))
        self.assertEqual(col_row(36), (0, 1))
        with self.assertRaises(Grid1080Error):
            col_row(1080)


class TestNeighbors(unittest.TestCase):
    def test_center_cell_eight(self):
        self.assertEqual(len(neighbors(cell_id(5, 5))), 8)

    def test_corner_cell_three(self):
        self.assertEqual(len(neighbors(0)), 3)

    def test_edge_cell_five(self):
        self.assertEqual(len(neighbors(cell_id(0, 5))), 5)

    def test_no_out_of_grid(self):
        for cid in range(N):
            for nb in neighbors(cid):
                self.assertTrue(0 <= nb < N)

    def test_neighbors_symmetric(self):
        a = cell_id(10, 10)
        b = cell_id(11, 11)
        self.assertIn(b, neighbors(a))
        self.assertIn(a, neighbors(b))


class TestVerify(unittest.TestCase):
    def test_verify_pass(self):
        cid = cell_id(7, 3)
        self.assertTrue(verify(cid, 7, 3))

    def test_wrong_cell_surfaced(self):
        with self.assertRaises(Grid1080Error):
            verify(cell_id(7, 3), 8, 3)  # 错格现形

    def test_verify_out_of_grid(self):
        with self.assertRaises(Grid1080Error):
            verify(0, 99, 99)


if __name__ == "__main__":
    unittest.main()
