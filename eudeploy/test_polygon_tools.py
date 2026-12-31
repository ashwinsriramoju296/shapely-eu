import unittest
from eudeploy.polygon_tools import ring_area_deg2, ring_centroid, simplify_ring, bbox


class TestPolygonTools(unittest.TestCase):
    def test_square_area(self):
        sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
        self.assertAlmostEqual(abs(ring_area_deg2(sq)), 1.0, places=9)
        self.assertAlmostEqual(abs(ring_area_deg2(sq + [(0, 0)])), 1.0, places=9)

    def test_centroid(self):
        sq = [(0, 0), (2, 0), (2, 2), (0, 2)]
        cx, cy = ring_centroid(sq)
        self.assertAlmostEqual(cx, 1.0, places=9)
        self.assertAlmostEqual(cy, 1.0, places=9)

    def test_simplify_removes_collinear(self):
        ring = [(0, 0), (0.5, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
        out = simplify_ring(ring, 0.01)
        self.assertLess(len(out), len(ring))
        self.assertEqual(out[0], out[-1])
        self.assertAlmostEqual(abs(ring_area_deg2(out)), 1.0, places=6)

    def test_simplify_keeps_corners_at_zero(self):
        ring = [(0, 0), (1, 0), (1, 1), (0, 1)]
        out = simplify_ring(ring, 0.0)
        self.assertEqual(len(out), 5)

    def test_bbox(self):
        self.assertEqual(bbox([(2, 3), (-1, 7), (5, 1)]), (-1, 1, 5, 7))

    def test_errors(self):
        with self.assertRaises(ValueError):
            ring_area_deg2([(0, 0), (1, 1)])
        with self.assertRaises(ValueError):
            ring_centroid([(0, 0), (1, 0), (2, 0)])


if __name__ == "__main__":
    unittest.main()
