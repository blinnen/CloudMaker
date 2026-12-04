import argparse
from pathlib import Path
from CloudMaker import cloud_svg


def main():
    parser = argparse.ArgumentParser(
        description="Generate an SVG cloud."
    )

    parser.add_argument("--width", type=float, help="width of the reference ellipse, in points (pt).")
    parser.add_argument("--height", type=float, help="height of the reference ellipse, in points (pt).")
    parser.add_argument("--arc-radius", type=float, default=10, help="nominal radius of the circular arcs, in points (pt).")
    parser.add_argument("--arc-angle", type=float, default=90, help="central angle of the circular arcs, in degrees.")
    parser.add_argument("--stroke-width", type=float, default=0.8, help="outline thickness, in points (pt).")
    parser.add_argument("--stroke-color", default="#000000", help="CSS color value for the outline.")
    parser.add_argument("--fill-color", default="none", help="CSS color value for the fill. Use 'none' for no fill.")
    parser.add_argument("--samples", type=int, default=5000, help="number of samples used to approximate the ellipse perimeter.")
    parser.add_argument("--output", default="cloud.svg", help="output SVG file path.")

    args = parser.parse_args()

    svg, arc_count, width, height = cloud_svg(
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
