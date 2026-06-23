from pathlib import Path
import cadquery as cq
import pandas as pd

from topology_extraction import get_topology_info
from stl_extraction import get_stl_features

results = []


models_dir = Path("models")

for cad_file in models_dir.iterdir():

    extension = cad_file.suffix.lower()

    if extension not in [".step", ".stp", ".stl"]:
        continue

    if extension in [".step", ".stp"]:
        model=cq.importers.importStep(str(cad_file))

        solid = model.val()
        bbox = model.val().BoundingBox()

        print(model)
        print("\n--geometry--")
        print("Length:", bbox.xlen)
        print("Width:", bbox.ylen)
        print("height:", bbox.zlen)

        print(f"Volume : {solid.Volume()}")
        print(f"Area :   {solid.Area()}")

        print(f"Faces : {len(solid.Faces())}")
        print(f"Edges : {len(solid.Edges())}")
        print(f"Vertices : {len(solid.Vertices())}")

        
        
        topology_data =  get_topology_info(solid)
        print("\n--topology--")

        for key, value in topology_data.items():
            print(f"{key}: {value}")
        
        
        
        results.append({
            "filename": cad_file.name,
            "length": bbox.xlen,
            "width": bbox.ylen,
            "height": bbox.zlen,
            "Volume": solid.Volume(),
            "surface_area": solid.Area(),
            "faces": len(solid.Faces()),
            "edges": len(solid.Edges()),
            "vertices": len(solid.Vertices()),

            **topology_data
        })

    elif extension == ".stl":
        print("\n--mesh geometry--")
        
        stl_data = get_stl_features(str(cad_file))

        for key, value in stl_data.items():
            print(f"{key}: {value}")

        results.append({
            "filename": cad_file.name,
            "file_type": "STL",

            **stl_data
        })
    

df = pd.DataFrame(results)

df.to_csv("results.csv", index=False)

print("Saved results.csv")



# .val and .boundingbox these are inbuilt methods of cadquery
# val is a method for finding workplane
# bounding box is for the smallest box which encloses the geometry.