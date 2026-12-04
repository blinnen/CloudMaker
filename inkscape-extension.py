import inkex
from inkex import Style
from CloudMaker import cloud_path


class CloudGenerator(inkex.EffectExtension):

    # =================================
    # PARAMETERS
    # =================================

    def add_arguments(self, pars):

        pars.add_argument("--width", type=float, default=50)
        pars.add_argument("--height", type=float, default=90)

        pars.add_argument("--arc_radius", type=float, default=10)
        pars.add_argument("--arc_angle", type=float, default=90)

        pars.add_argument("--stroke_width", type=float, default=0.8)
        pars.add_argument("--stroke_color", default="#000000")
        pars.add_argument("--fill_color", default="none")

        pars.add_argument("--samples", type=int, default=10000)

    # =================================
    # MAIN EFFECT
    # =================================

    def effect(self):

        # ---------------------------------
        # 1. Generate cloud geometry
        # ---------------------------------

        path_data, arc_count, bounds = cloud_path(
            WIDTH=self.options.width,
            HEIGHT=self.options.height,
            ARC_RADIUS=self.options.arc_radius,
            ARC_ANGLE=self.options.arc_angle,
            samples=self.options.samples
        )

        min_x, min_y, max_x, max_y = bounds

        # ---------------------------------
        # 2. Convert points from pt to
        #    Inkscape document units
        # ---------------------------------

        scale = self.svg.unittouu("1pt")

        # ---------------------------------
        # 3. Calculate stroke padding
        # ---------------------------------

        stroke_width = self.svg.unittouu(
            f"{self.options.stroke_width}pt"
        )

        # ---------------------------------
        # 4. Create SVG path element
        # ---------------------------------

        path = inkex.PathElement()

        path.set("d", path_data)

        path.style = Style({
            "fill": self.options.fill_color,
            "stroke": self.options.stroke_color,
            "stroke-width": str(stroke_width),
            "stroke-linejoin": "round"
        })

        # ---------------------------------
        # 5. Calculate cloud center
        # ---------------------------------

        cloud_center_x = (min_x + max_x) / 2
        cloud_center_y = (min_y + max_y) / 2

        # ---------------------------------
        # 6. Determine insertion position
        # ---------------------------------

        if self.svg.selection:

            selection_bbox = self.svg.selection.bounding_box()

            if selection_bbox is None:
                raise inkex.AbortExtension(
                    "Unable to determine selection bounds."
                )

            target_x = (selection_bbox.left + selection_bbox.right) / 2
            target_y = (selection_bbox.top + selection_bbox.bottom) / 2

        else:
            page_width = self.svg.unittouu(self.svg.get('width'))
            page_height = self.svg.unittouu(self.svg.get('height'))

            target_x = page_width / 2
            target_y = page_height / 2

        # ---------------------------------
        # 7. Calculate translation
        # ---------------------------------

        offset_x = target_x - cloud_center_x * scale
        offset_y = target_y - cloud_center_y * scale

        path.set(
            "transform",
            f"translate({offset_x},{offset_y}) scale({scale})"
        )

        # ---------------------------------
        # 8. Insert into current layer
        # ---------------------------------

        self.svg.get_current_layer().add(path)


if __name__ == "__main__":
    CloudGenerator().run()
