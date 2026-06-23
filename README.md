# CAD Feature Extraction

A Python-based CAD feature extraction pipeline for analyzing STEP/STP and STL files.

This project extracts geometric, topological, and mesh-based properties from CAD models and exports the results into a structured CSV dataset for further analysis, feature recognition, or machine learning applications.

---

## Supported CAD Formats

### STEP / STP

STEP files preserve CAD topology and geometry information.

Supported extensions:

* `.step`
* `.stp`

### STL

STL files store triangulated mesh representations.

Supported extension:

* `.stl`

---

## Features Extracted

### Geometry Features (STEP/STP)

* Length (Bounding Box X Dimension)
* Width (Bounding Box Y Dimension)
* Height (Bounding Box Z Dimension)
* Volume
* Surface Area
* Number of Faces
* Number of Edges
* Number of Vertices

### Topology Features (STEP/STP)

* Plane Face Count
* Cylinder Face Count
* Cone Face Count
* Sphere Face Count
* BSpline Face Count
* Estimated Hole Count (based on cylindrical face count)

### Mesh Features (STL)

* Length
* Width
* Height
* Volume
* Surface Area
* Number of Mesh Faces (Triangles)
* Number of Mesh Vertices
* Watertight Status
* Euler Number

---

## Project Structure

```text
cad_feature_extraction/
│
├── models/
│   ├── bucket.STEP
│   ├── bracket.stp
│   └── cable_holder_vcd.stl
│
├── extract_features.py
├── topology_extraction.py
├── stl_extraction.py
│
├── results.csv
├── requirements.txt
└── README.md
```

---

## Architecture

```text
CAD Files
    │
    ├── STEP / STP
    │       │
    │       ├── Geometry Extraction
    │       └── Topology Extraction
    │
    └── STL
            │
            └── Mesh Feature Extraction
                    │
                    ▼
               results.csv
```

---

## Installation

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Or using UV:

```bash
uv venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

or

```bash
uv pip install -r requirements.txt
```

---

## Usage

Place CAD files inside the `models/` directory.

Run:

```bash
uv run extract_features.py
```

or

```bash
python extract_features.py
```

---

## Example Output

```csv
filename,file_type,length,width,height,volume,surface_area
bucket.STEP,STEP,...
CBCALHN.stp,STEP,...
cable_holder_vcd.stl,STL,...
```

---

## Current Limitations

* Hole detection is currently estimated using cylindrical face counts.
* STL files do not preserve CAD topology.
* Advanced manufacturing feature recognition is not yet implemented.

---

## Future Work

* Accurate hole detection
* Pocket detection
* Boss detection
* Fillet and chamfer recognition
* Feature classification using machine learning
* STEP assembly support
* Point cloud generation
* Deep learning based CAD feature recognition

---

## Technologies Used

* Python
* CadQuery
* OpenCascade
* Trimesh
* Pandas
* UV
* Git/GitHub

```
```
