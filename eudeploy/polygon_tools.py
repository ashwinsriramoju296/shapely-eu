"""GeoGuard EU ring helpers (EU upgrade for shapely-eu, BSD-3-Clause upstream)."""


def _check_ring(ring):
    if len(ring) < 3:
        raise ValueError("ring needs at least 3 points")


def ring_area_deg2(ring):
    """Signed shoelace area; open or closed ring accepted."""
    _check_ring(ring)
    pts = list(ring)
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    area = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        area += x1 * y2 - x2 * y1
    return area / 2.0


def ring_centroid(ring):
    """Area-weighted centroid of a simple polygon ring."""
    _check_ring(ring)
    pts = list(ring)
    if pts[0] != pts[-1]:
        pts.append(pts[0])
    a = ring_area_deg2(pts)
    if abs(a) < 1e-15:
        raise ValueError("degenerate ring")
    cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        cross = x1 * y2 - x2 * y1
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    return (cx / (6.0 * a), cy / (6.0 * a))


def _perpendicular_distance(p, a, b):
    if a == b:
        return ((p[0] - a[0]) ** 2 + (p[1] - a[1]) ** 2) ** 0.5
    dx, dy = b[0] - a[0], b[1] - a[1]
    num = abs(dy * p[0] - dx * p[1] + b[0] * a[1] - b[1] * a[0])
    return num / ((dx * dx + dy * dy) ** 0.5)


def _rdp(points, tolerance):
    if len(points) < 3:
        return list(points)
    start, end = points[0], points[-1]
    dmax, index = 0.0, 0
    for i in range(1, len(points) - 1):
        d = _perpendicular_distance(points[i], start, end)
        if d > dmax:
            dmax, index = d, i
    if dmax > tolerance:
        left = _rdp(points[: index + 1], tolerance)
        right = _rdp(points[index:], tolerance)
        return left[:-1] + right
    return [start, end]


def simplify_ring(ring, tolerance):
    """Douglas-Peucker simplification; returns a closed ring."""
    _check_ring(ring)
    if tolerance < 0:
        raise ValueError("tolerance must be >= 0")
    pts = list(ring)
    closed = pts[0] == pts[-1]
    if closed:
        pts = pts[:-1]
    far = max(range(len(pts)), key=lambda i: (pts[i][0] - pts[0][0]) ** 2 + (pts[i][1] - pts[0][1]) ** 2)
    rotated = pts[far:] + pts[:far] + [pts[far]]
    out = _rdp(rotated, tolerance)
    if out[0] == out[-1]:
        return out
    if closed:
        out.append(out[0])
    return out


def bbox(ring):
    _check_ring(ring)
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    return (min(xs), min(ys), max(xs), max(ys))
