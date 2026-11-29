
import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../src")
    )
)

from project import (
    Board, Component, Track,
    DesignRules, PCBDesign
)

from algorithm import (
    check_board_boundaries,
    check_track_width,
    check_component_overlap,
    analyze_design
)


class TestPCBAnalyzer(unittest.TestCase):

    def setUp(self):
        self.design = PCBDesign(
            Board(100, 100),
            [
                Component("R1", 10, 10, 5, 5),
                Component("C1", 30, 30, 5, 5)
            ],
            [
                Track("T1", 10, 20, 40, 20, 0.3)
            ],
            DesignRules(0.2, 0.5)
        )

    def test_board_boundary(self):
        self.assertEqual(
            check_board_boundaries(self.design), []
        )

    def test_track_width(self):
        self.assertEqual(
            check_track_width(self.design), []
        )

    def test_component_overlap(self):
        self.assertEqual(
            check_component_overlap(self.design), []
        )

    def test_invalid_track_width(self):
        self.design.tracks[0].width = 0.1

        self.assertTrue(
            check_track_width(self.design)
        )

    def test_outside_component(self):
        self.design.components[0].x = 110

        self.assertTrue(
            check_board_boundaries(self.design)
        )

    def test_overlapping_components(self):
        self.design.components[1].x = 12
        self.design.components[1].y = 12

        self.assertTrue(
            check_component_overlap(self.design)
        )

    def test_analyzer(self):
        result = analyze_design(self.design)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
