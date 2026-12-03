# Vibe coded with ChatGPT by @blinnen
# -----------------------------------

import math

# =================================
# PARAMETRI DELLA NUVOLA
# =================================

WIDTH = 70        # larghezza complessiva desiderata
HEIGHT = 100      # altezza complessiva desiderata

ARC_RADIUS = 10   # raggio nominale dei singoli archi; default 10
ARC_ANGLE = 90    # angolo dei singoli archi; default 90

STROKE_WIDTH = 0.8          # default 0.8
STROKE_COLOR = "#000000"
FILL_COLOR = "none"

OUTPUT = "./cloud.svg"

# =================================
# GENERAZIONE DEL PROFILO
# =================================

rx = WIDTH / 2 - ARC_RADIUS
ry = HEIGHT / 2 - ARC_RADIUS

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

# Creazione del tracciato SVG
x0, y0 = result[0]
path = f"M {x0:.3f},{y0:.3f}"

for i in range(1, arc_count + 1):
    x, y = result[i % arc_count]
    px, py = result[(i-1) % arc_count]

    chord = math.hypot(x-px, y-py)
    radius = chord / (
        2 * math.sin(arc_angle_rad / 2)
    )

    path += (
        f" A {radius:.3f},{radius:.3f}"
        f" 0 0 1 {x:.3f},{y:.3f}"
    )

path += " Z"

# Esportazione SVG
svg = f'''<svg xmlns="http://www.w3.org/2000/svg"
     width="{WIDTH}pt"
     height="{HEIGHT}pt"
     viewBox="0 0 {WIDTH} {HEIGHT}">
  <path d="{path}"
        fill="{FILL_COLOR}"
        stroke="{STROKE_COLOR}"
        stroke-width="{STROKE_WIDTH}"
        stroke-linejoin="round"/>
</svg>'''

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(svg)

print(f"Nuvola creata:   {OUTPUT}")
print(f"Numero di archi: {arc_count}")
