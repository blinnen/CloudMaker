import argparse
from pathlib import Path

from CloudMaker import generate_cloud


def main():
    parser = argparse.ArgumentParser(
        description="Generate an SVG cloud."
    )

    parser.add_argument("--width", type=float)
    parser.add_argument("--height", type=float)
    parser.add_argument("--arc-radius", type=float, default=10)
    parser.add_argument("--arc-angle", type=float, default=90)
    parser.add_argument("--stroke-width", type=float, default=0.8)
    parser.add_argument("--stroke-color", default="#000000")
    parser.add_argument("--fill-color", default="none")
    parser.add_argument("--samples", type=int, default=5000)
    parser.add_argument("--output", default="cloud.svg")

    args = parser.parse_args()

    svg, arc_count, width, height = generate_cloud(
        WIDTH=args.width,
        HEIGHT=args.height,
        ARC_RADIUS=args.arc_radius,
        ARC_ANGLE=args.arc_angle,
        STROKE_WIDTH=args.stroke_width,
        STROKE_COLOR=args.stroke_color,
        FILL_COLOR=args.fill_color,
        samples=args.samples
    )

    Path(args.output).write_text(svg, encoding="utf-8")

    print(f"Cloud generated: {args.output}")
    print(f"Number of arcs:  {arc_count}")
    print(f"SVG dimensions:  W:{width:.2f} × H:{height:.2f} pt")


if __name__ == "__main__":
    main()
