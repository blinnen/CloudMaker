# CloudMaker

**CloudMaker** is a parametric SVG cloud shape generator.

It provides a Python geometry engine capable of generating classic cloud-shaped SVG paths, commonly used in network diagrams, technical illustrations, flowcharts, and visual documentation.  
The project is designed to be independent of any specific graphics application. Its core functionality focuses exclusively on generating vector geometry, while additional tools provide different ways to use and export the generated shapes.


## Features

- Generate parametric cloud-shaped SVG paths.
- Customize cloud dimensions and proportions.
- Control the curvature and distribution of the arcs forming the cloud.
- Configure fill color, stroke color, and stroke width.
- Calculate accurate geometric bounding boxes.
- Export standalone SVG files through the command-line interface.
- Integrate with Inkscape through a dedicated extension.
- Use the core geometry engine independently in other Python projects.


## Project Architecture

CloudMaker is organized into three main components:

### 1. Core Geometry Engine

The core module is responsible for generating the cloud geometry.

It takes a set of geometric parameters and produces SVG path data, together with additional information such as the number of arcs and the resulting bounding box.

### 2. Command-Line Interface (CLI)

The CLI provides a convenient way to generate complete, standalone SVG files directly from the terminal.

It uses the core geometry engine and handles SVG document creation, styling, and file export.

### 3. Inkscape Extension

The Inkscape extension integrates CloudMaker into Inkscape, allowing users to generate and insert cloud shapes directly into their documents.

It uses the same core geometry engine, while handling Inkscape-specific operations such as parameter input, object styling, and path insertion.


## Requirements

- Python 3.
- Inkscape 1.4 or later, if using the Inkscape extension.

The core geometry engine uses only Python standard-library modules and does not require Inkscape or third-party packages.


## Installation

Clone or download the repository:

```bash
git clone https://github.com/blinnen/CloudMaker.git
cd CloudMaker
```

The core geometry engine can be used independently of the optional tools.

### Inkscape extension installation

To install the Inkscape integration:

1. Locate your Inkscape user extensions directory:
   - Open Inkscape.
   - Go to **Edit → Preferences → System**.
   - Find the **User extensions** directory.
2. Copy the following three files into that directory or in a subdirectory:

```text
cloud_maker.inx
inkscape-extension.py
CloudMaker.py
```

Each file has a specific purpose:

- **`cloud_maker.inx`** – Inkscape extension descriptor. Defines the extension metadata, user interface, and input parameters.
- **`inkscape-extension.py`** – Inkscape integration script. Handles user input, styling, positioning, and insertion of the generated cloud into the current document.
- **`CloudMaker.py`** – Core geometry module. Generates the SVG path used by the extension.

All three files must be placed in the same directory so that the integration script can import the core geometry module.

3. Restart Inkscape.

After installation, CloudMaker will be available under **Extensions → Render → CloudMaker**.

### Development Installation

During development, you can avoid copying the extension files every time they are modified.

#### Windows

On Windows, create a directory junction from the Inkscape extensions directory to the project directory (or to the directory containing the extension files).

For example:

```bat
mklink /J "INKSCAPE_EXTENSION_DIRECTORY\CloudMaker" "D:\Dev\CloudMaker"
```

Adjust both paths to match your system.

This allows Inkscape to load the extension directly from the development directory.


## Usage

CloudMaker can be used in different ways depending on the intended workflow.

### Python API

The core geometry engine can be imported and used directly from Python.

The main function is:

```python
from CloudMaker import cloud_path

path, arc_count, bounds = cloud_path(
    WIDTH,
    HEIGHT,
    ARC_RADIUS=10,
    ARC_ANGLE=90,
    samples=5000
)
```

The function returns:

- `path`: SVG path data representing the generated cloud.
- `arc_count`: number of circular arcs used to construct the cloud.
- `bounds`: geometric bounding box in the form `(min_x, min_y, max_x, max_y)`.

The returned path data can be used in any SVG document or further processed by other applications.

### Command-Line Interface

The CLI allows users to generate standalone SVG files without opening a graphics application.

Example:

```bash
python cli.py --width 50 --height 90 --arc-radius 10 --arc-angle 90
```

The available arguments and export options can be inspected with:

```bash
python cli.py --help
```

### Inkscape Extension

The Inkscape extension provides a graphical interface for generating cloud shapes directly inside Inkscape.

1. Open an Inkscape document.
2. Optionally select an object to use as the positioning reference.
3. Open **Extensions → Render → CloudMaker**.
4. Configure the desired parameters.
5. Click **Apply**.

The generated cloud is inserted as an editable SVG path into the current document.  
When an object is selected, the cloud is positioned at the center of the selection; otherwise, it is positioned at the center of the visible canvas.

**Important:** For the Inkscape extension to work correctly, the document coordinate system must use **points (pt)** as its units. If the document uses a different unit system (such as mm, cm, or px), the generated cloud may have incorrect dimensions.

Before using the extension, open **File → Document Properties** and set the page units to pt.


## Geometry Parameters

The geometry engine uses the following parameters:

| Parameter | Description | Default |
|---|---|---:|
| Width | Width of the reference ellipse, in points (pt). | - |
| Height | Height of the reference ellipse, in points (pt). | - |
| Arc Radius | Nominal radius of the circular arcs forming the cloud. | 10 |
| Arc Angle | Central angle of each circular arc, in degrees. | 90 |
| Samples | Number of samples used to approximate the ellipse perimeter. | 5000 |

The SVG export tools provide additional styling parameters:

| Parameter | Description | Default |
|---|---|---|
| Stroke Width | Outline thickness, in points (pt). | 0.8 |
| Stroke Color | CSS color value used for the outline. | `#000000` |
| Fill Color | CSS color value used for the fill. | `none` |


## Project Structure

| File | Responsibility |
|---|---|
| `CloudMaker.py` | Core geometry engine and SVG path generation. |
| `cli.py` | Command-line interface and standalone SVG export. |
| `cloud_maker.inx` | Inkscape extension descriptor and user interface definition. |
| `inkscape-extension.py` | Inkscape-specific integration. |

The core geometry module is independent of the CLI and Inkscape integration. Both tools use the same geometry engine.


## AI Disclosure

This project was developed with substantial assistance from generative AI.

AI tools were used for most of the code generation, implementation and debugging. The project was guided by the human maintainer, who defined the requirements, directed the development process, reviewed the generated code and made additional adjustments and refinements.


## Disclaimer

This software is provided "AS IS", without warranty of any kind. It may contain bugs, errors or unexpected behavior. Use it at your own risk.  
The author shall not be held liable for any damage, data loss or other issues arising from the use of this software, to the fullest extent permitted by applicable law.

Always keep backups of your original files before using this extension.
