# -----------------------------------
# Vibe coded with ChatGPT by @blinnen
# -----------------------------------

import math

# =================================
# PARAMETRI DELLA NUVOLA
# =================================

WIDTH = 50        # larghezza complessiva desiderata
HEIGHT = 90      # altezza complessiva desiderata

ARC_RADIUS = 10   # raggio nominale dei singoli archi; default 10
ARC_ANGLE = 90    # angolo dei singoli archi; default 90

STROKE_WIDTH = 0.8          # default 0.8
STROKE_COLOR = "#000000"
FILL_COLOR = "none"

OUTPUT = "./cloud.svg"

# =================================
# GENERAZIONE DEL PROFILO
# =================================

rx = WIDTH / 2
ry = HEIGHT / 2

if rx <= 0 or ry <= 0:
    raise ValueError("Dimensions too small for the choosen radius.")

# Campionamento dell'ellisse
samples = 50000
points = []

for i in range(samples + 1):
    angle = 2 * math.pi * i / samples
    x = WIDTH / 2 + rx * math.cos(angle)
    y = HEIGHT / 2 + ry * math.sin(angle)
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
result = []

for i in range(arc_count):
    target = perimeter * i / arc_count

    j = next(
        j for j in range(len(lengths))
        if lengths[j] >= target
    )

    prev = j - 1
    fraction = (
        (target - lengths[prev]) /
        (lengths[j] - lengths[prev])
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

x0, y0 = result[0]
path = f"M {x0:.3f},{y0:.3f}"

# Punti utilizzati per calcolare il bounding box
outline_points = []

for i in range(arc_count):
    px, py = result[i]
    x, y = result[(i + 1) % arc_count]

    chord = math.hypot(x - px, y - py)

    radius = chord / (
        2 * math.sin(arc_angle_rad / 2)
    )

    path += (
        f" A {radius:.3f},{radius:.3f}"
        f" 0 0 1 {x:.3f},{y:.3f}"
    )

    # Centro dell'arco circolare
    dx = x - px
    dy = y - py

    half_chord = chord / 2
    height = math.sqrt(radius**2 - half_chord**2)

    center_x = (px + x) / 2 - (dy / chord) * height
    center_y = (py + y) / 2 + (dx / chord) * height

    # Angoli dei due estremi rispetto al centro
    start_angle = math.atan2(py - center_y, px - center_x)
    end_angle = math.atan2(y - center_y, x - center_x)

    # Ampiezza dell'arco in senso orario SVG
    sweep = (end_angle - start_angle) % (2 * math.pi)

    # Campionamento dell'arco
    arc_samples = 500

    for j in range(arc_samples + 1):
        angle = start_angle + sweep * j / arc_samples

        sx = center_x + radius * math.cos(angle)
        sy = center_y + radius * math.sin(angle)

        outline_points.append((sx, sy))

path += " Z"

# =================================
# CALCOLO DELLE DIMENSIONI FINALI
# =================================

min_x = min(p[0] for p in outline_points)
max_x = max(p[0] for p in outline_points)

min_y = min(p[1] for p in outline_points)
max_y = max(p[1] for p in outline_points)

# Margine per lo spessore del contorno
padding = STROKE_WIDTH / 2

min_x -= padding
min_y -= padding

svg_width = max_x - min_x + 2 * padding
svg_height = max_y - min_y + 2 * padding

# =================================
# ESPORTAZIONE SVG
# =================================

svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
     width="{svg_width:.3f}pt"
     height="{svg_height:.3f}pt"
     viewBox="{min_x:.3f} {min_y:.3f} {svg_width:.3f} {svg_height:.3f}">
  <path d="{path}"
        fill="{FILL_COLOR}"
        stroke="{STROKE_COLOR}"
        stroke-width="{STROKE_WIDTH}"
        stroke-linejoin="round"/>
</svg>'''

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(svg)

print(f"Nuvola creata:      {OUTPUT}")
print(f"Numero di archi:    {arc_count}")
print(f"Dimensioni ellisse: {WIDTH} x {HEIGHT} pt")
print(f"Dimensioni SVG:     {svg_width:.2f} x {svg_height:.2f} pt")
