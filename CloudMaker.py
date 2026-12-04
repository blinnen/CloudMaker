# ------------------------------------------------
# CloudMaker - Vibe coded with ChatGPT by @blinnen
# ------------------------------------------------

import math
from bisect import bisect_left

# =================================
# PARAMETRI DELLA NUVOLA
# =================================

WIDTH = 50        # larghezza complessiva desiderata
HEIGHT = 90       # altezza complessiva desiderata

ARC_RADIUS = 10   # raggio nominale dei singoli archi; default 10
ARC_ANGLE = 90    # angolo dei singoli archi; default 90

STROKE_WIDTH = 0.8          # default 0.8
STROKE_COLOR = "#000000"
FILL_COLOR = "none"

OUTPUT = "./cloud.svg"

# =================================
# VALIDAZIONE PARAMETRI
# =================================

numeric_params = [
    WIDTH,
    HEIGHT,
    ARC_RADIUS,
    ARC_ANGLE,
    STROKE_WIDTH
]

if not all(math.isfinite(v) for v in numeric_params):
    raise ValueError("All numeric parameters must be finite.")

if WIDTH <= 0 or HEIGHT <= 0:
    raise ValueError("WIDTH and HEIGHT must be greater than zero.")

if ARC_RADIUS <= 0:
    raise ValueError("ARC_RADIUS must be greater than zero.")

if not 0 < ARC_ANGLE <= 180:
    raise ValueError("ARC_ANGLE must be between 0 and 180 degrees.")

if STROKE_WIDTH < 0:
    raise ValueError("STROKE_WIDTH cannot be negative.")

# =================================
# GENERAZIONE DEL PROFILO
# =================================

rx = WIDTH / 2
ry = HEIGHT / 2

# Campionamento dell'ellisse
samples = 50000
points = []

for i in range(samples + 1):
    angle = 2 * math.pi * i / samples
    x = rx + rx * math.cos(angle)
    y = ry + ry * math.sin(angle)
    points.append((x, y))

# Calcolo della lunghezza del perimetro
lengths = [0.0]

for i in range(1, len(points)):
    dx = points[i][0] - points[i-1][0]
    dy = points[i][1] - points[i-1][1]
    lengths.append(lengths[-1] + math.hypot(dx, dy))

perimeter = lengths[-1]

# Numero automatico degli archi
arc_angle_rad = math.radians(ARC_ANGLE)
arc_length = ARC_RADIUS * arc_angle_rad
arc_count = max(6, round(perimeter / arc_length))

# Estrazione dei punti equidistanti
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
# CREAZIONE DEL TRACCIATO SVG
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
    # Raggio dell'arco
    # ---------------------------------

    radius = chord / (
        2 * math.sin(arc_angle_rad / 2)
    )
    half_chord = chord / 2
    height = math.sqrt(
        max(0.0, radius**2 - half_chord**2)
    )

    # ---------------------------------
    # Centro dell'arco
    # ---------------------------------

    center_x = (px + x) / 2 - (dy / chord) * height
    center_y = (py + y) / 2 + (dx / chord) * height

    # ---------------------------------
    # Angoli dell'arco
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
    # Comando SVG
    # ---------------------------------

    path_parts.append(
        f"A {radius:.6f},{radius:.6f}"
        f" 0 0 1 {x:.6f},{y:.6f}"
    )

    # ---------------------------------
    # Bounding box preciso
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
# CALCOLO DEL BOUNDING BOX
# =================================

min_x = min(p[0] for p in outline_points)
max_x = max(p[0] for p in outline_points)

min_y = min(p[1] for p in outline_points)
max_y = max(p[1] for p in outline_points)

# Margine per lo spessore del contorno
padding = STROKE_WIDTH / 2

view_min_x = min_x - padding
view_min_y = min_y - padding

svg_width = max_x - min_x + 2 * padding
svg_height = max_y - min_y + 2 * padding

# =================================
# ESPORTAZIONE SVG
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

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(svg)

# =================================
# REPORT
# =================================

print(f"Nuvola creata:       {OUTPUT}")
print(f"Numero di archi:     {arc_count}")
print(f"Raggio nominale:     {ARC_RADIUS} pt")
print(f"Angolo archi:        {ARC_ANGLE}°")
print(f"Ellisse di guida:    {WIDTH} x {HEIGHT} pt")
print(f"Dimensioni SVG:      {svg_width:.2f} x {svg_height:.2f} pt")
