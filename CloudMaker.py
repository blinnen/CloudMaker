# ----------------------------------------------------
# CloudMaker - MIT Licese - Copyright (c) 2026 blinnen
# ----------------------------------------------------

import math
from bisect import bisect_left

def cloud_path(WIDTH, HEIGHT, ARC_RADIUS=10, ARC_ANGLE=90, samples=5000):
    """
    Generates the geometric path of a cloud composed of circular arcs.

    Parameters
    ----------
    WIDTH : float
        Desired overall width of the elliptical guide, in pt.

    HEIGHT : float
        Desired overall height of the elliptical guide, in pt.

    ARC_RADIUS : float
        Nominal radius of the individual arcs, in pt.
        Default: 10.

    ARC_ANGLE : float
        Central angle of each individual arc, in degrees.
        Must be greater than 0 and less than or equal to 180.
        Default: 90.

    STROKE_WIDTH : float
        Width of the SVG outline stroke, in pt.
        Default: 0.8.

    STROKE_COLOR : str
        Color of the SVG outline.
        Default: "#000000".

    FILL_COLOR : str
        Fill color of the SVG shape.
        Default: "none".

    samples : int
        Number of sampling intervals used to approximate the elliptical guide profile.
        Default: 50000.
    
    Raises
    ------
    ValueError
        If numeric parameters are not finite,
        dimensions or radius are not positive,
        ARC_ANGLE is outside the valid range.

    Returns
    -------
    path : str
        SVG path data.

    arc_count : int
        Number of circular arcs.

    bounds : tuple
        Geometric bounding box (min_x, min_y, max_x, max_y).
    """

    # =================================
    # PARAMETER VALIDATION
    # =================================

    numeric_params = [
        WIDTH,
        HEIGHT,
        ARC_RADIUS,
        ARC_ANGLE
    ]

    if not all(math.isfinite(v) for v in numeric_params):
        raise ValueError("All numeric parameters must be finite.")

    if WIDTH <= 0 or HEIGHT <= 0:
        raise ValueError("WIDTH and HEIGHT must be greater than zero.")

    if ARC_RADIUS <= 0:
        raise ValueError("ARC_RADIUS must be greater than zero.")

    if not 0 < ARC_ANGLE <= 180:
        raise ValueError("ARC_ANGLE must be between 0 and 180 degrees.")

    # =================================
    # PROFILE GENERATION
    # =================================

    rx = WIDTH / 2
    ry = HEIGHT / 2

    points = []

    for i in range(samples + 1):
        angle = 2 * math.pi * i / samples

        x = rx + rx * math.cos(angle)
        y = ry + ry * math.sin(angle)

        points.append((x, y))

    lengths = [0.0]

    for i in range(1, len(points)):
        dx = points[i][0] - points[i-1][0]
        dy = points[i][1] - points[i-1][1]

        lengths.append(
            lengths[-1] + math.hypot(dx, dy)
        )

    perimeter = lengths[-1]

    arc_angle_rad = math.radians(ARC_ANGLE)
    arc_length = ARC_RADIUS * arc_angle_rad

    arc_count = max(
        6,
        round(perimeter / arc_length)
    )

    result = [points[0]]

    for i in range(1, arc_count):

        target = perimeter * i / arc_count

        j = bisect_left(lengths, target, lo=1)
        prev = j - 1

        segment_length = lengths[j] - lengths[prev]

        fraction = (
            (target - lengths[prev]) / segment_length
        )

        x = points[prev][0] + fraction * (
            points[j][0] - points[prev][0]
        )

        y = points[prev][1] + fraction * (
            points[j][1] - points[prev][1]
        )

        result.append((x, y))

    # =================================
    # SVG PATH CREATION
    # =================================

    TAU = 2 * math.pi

    x0, y0 = result[0]

    path_parts = [
        f"M {x0:.6f},{y0:.6f}"
    ]

    outline_points = []

    for i in range(arc_count):

        px, py = result[i]
        x, y = result[(i + 1) % arc_count]

        dx = x - px
        dy = y - py

        chord = math.hypot(dx, dy)

        if chord == 0:
            raise ValueError("Invalid arc: zero-length chord.")

        # ---------------------------------
        # Arc's radius
        # ---------------------------------

        radius = chord / (
            2 * math.sin(arc_angle_rad / 2)
        )

        half_chord = chord / 2

        center_offset = math.sqrt(
            max(0.0, radius**2 - half_chord**2)
        )

        # ---------------------------------
        # Arc's center
        # ---------------------------------

        center_x = (px + x) / 2 - (dy / chord) * center_offset
        center_y = (py + y) / 2 + (dx / chord) * center_offset

        # ---------------------------------
        # Arc's angles
        # ---------------------------------

        start_angle = math.atan2(
            py - center_y,
            px - center_x
        )

        end_angle = math.atan2(
            y - center_y,
            x - center_x
        )

        sweep = (end_angle - start_angle) % TAU

        # ---------------------------------
        # SVG command
        # ---------------------------------

        path_parts.append(
            f"A {radius:.6f},{radius:.6f}"
            f" 0 0 1 {x:.6f},{y:.6f}"
        )

        # ---------------------------------
        # Precise bounding box
        # ---------------------------------

        outline_points.extend([
            (px, py),
            (x, y)
        ])

        cardinal_angles = [
            0,
            math.pi / 2,
            math.pi,
            3 * math.pi / 2
        ]

        for angle in cardinal_angles:

            delta = (angle - start_angle) % TAU

            if delta <= sweep + 1e-12:

                sx = center_x + radius * math.cos(angle)
                sy = center_y + radius * math.sin(angle)

                outline_points.append((sx, sy))

    path_parts.append("Z")

    path = " ".join(path_parts)

    # =================================
    # GEOMETRIC BOUNDING BOX
    # =================================

    min_x = min(p[0] for p in outline_points)
    max_x = max(p[0] for p in outline_points)

    min_y = min(p[1] for p in outline_points)
    max_y = max(p[1] for p in outline_points)

    bounds = (min_x, min_y, max_x, max_y)

    return path, arc_count, bounds


def cloud_svg(WIDTH, HEIGHT, ARC_RADIUS=10, ARC_ANGLE=90, STROKE_WIDTH=0.8, STROKE_COLOR="#000000", FILL_COLOR="none", samples=5000):
    """
    Generates an SVG cloud shape composed of circular arcs distributed along an elliptical guide profile.

    Parameters
    ----------
    WIDTH : float
        Desired overall width of the elliptical guide, in pt.

    HEIGHT : float
        Desired overall height of the elliptical guide, in pt.

    ARC_RADIUS : float
        Nominal radius of the individual arcs, in pt.
        Default: 10.

    ARC_ANGLE : float
        Central angle of each individual arc, in degrees.
        Must be greater than 0 and less than or equal to 180.
        Default: 90.

    STROKE_WIDTH : float
        Width of the SVG outline stroke, in pt.
        Default: 0.8.

    STROKE_COLOR : str
        Color of the SVG outline.
        Default: "#000000".

    FILL_COLOR : str
        Fill color of the SVG shape.
        Default: "none".

    samples : int
        Number of sampling intervals used to approximate the elliptical guide profile.
        Default: 50000.

    Returns
    -------
    svg : str
        Complete SVG document as a string.

    arc_count : int
        Number of circular arcs used to generate the cloud profile.

    svg_width : float
        Calculated width of the SVG bounding box, including stroke padding, in pt.

    svg_height : float
        Calculated height of the SVG bounding box, including stroke padding, in pt.

    Raises
    ------
    ValueError
        If STROKE_WIDTH is negative.

    Notes
    -----
    The number of arcs is automatically calculated from the elliptical perimeter, ARC_RADIUS and ARC_ANGLE.
    The SVG bounding box is calculated from the actual arc geometry, including cardinal extrema and stroke padding.
    The SVG document is returned as a string and is not saved to disk.
    """

    # =================================
    # PARAMETER VALIDATION
    # =================================

    if not math.isfinite(STROKE_WIDTH) or STROKE_WIDTH < 0:
        raise ValueError("STROKE_WIDTH must be finite and non-negative.")

    # =================================
    # GEOMETRY GENERATION
    # =================================

    path, arc_count, bounds = cloud_path(
        WIDTH=WIDTH,
        HEIGHT=HEIGHT,
        ARC_RADIUS=ARC_RADIUS,
        ARC_ANGLE=ARC_ANGLE,
        samples=samples
    )

    min_x, min_y, max_x, max_y = bounds

    # =================================
    # BOUNDING BOX WITH STROKE PADDING
    # =================================

    padding = STROKE_WIDTH / 2

    view_min_x = min_x - padding
    view_min_y = min_y - padding

    svg_width = max_x - min_x + 2 * padding
    svg_height = max_y - min_y + 2 * padding

    # =================================
    # SVG EXPORT
    # =================================

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
         width="{svg_width:.6f}pt"
         height="{svg_height:.6f}pt"
         viewBox="{view_min_x:.6f} {view_min_y:.6f} {svg_width:.6f} {svg_height:.6f}">
      <path d="{path}"
            fill="{FILL_COLOR}"
            stroke="{STROKE_COLOR}"
            stroke-width="{STROKE_WIDTH}"
            stroke-linejoin="round"/>
    </svg>'''

    return svg, arc_count, svg_width, svg_height
