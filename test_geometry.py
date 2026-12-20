import unittest
from geometry import area, clip, union_area, width_union


class GeometryTests(unittest.TestCase):
    def test_width(self):
        self.assertEqual(width_union([(4, 8), (0, 5), (9, 11)]), 10)

    def test_overlap_boundary(self):
        candidate = (0, 0, 10, 10)
        for width in (4, 5, 6):
            products = [(0, 0, width, 12), (1, 1, 4, 8), (15, 0, 20, 10)]
            covered = union_area([part for p in products if (part := clip(candidate, p))])
            self.assertEqual(covered, width * 10)
            self.assertEqual(covered / area(candidate) >= .5, width >= 5)

    def test_empty(self):
        self.assertEqual(union_area([]), 0)
