from pathlib import Path
import cadquery as cq
import pandas as pd


results = []


models_dir = Path("models")

for cad_file in models_dir.iterdir():
    if cad_file.suffix.lower() not in [".step", ".stp"]:
        continue


    model=cq.importers.importStep(
        "models/bucket.STEP"
    )

    solid = model.val()
    bbox = model.val().BoundingBox()

    print(model)

    print("Length:", bbox.xlen)
    print("Width:", bbox.ylen)
    print("height:", bbox.zlen)

    print(f"Volume : {solid.Volume()}")
    print(f"Area :   {solid.Area()}")

    print(f"Faces : {len(solid.Faces())}")
    print(f"Edges : {len(solid.Edges())}")
    print(f"Vertices : {len(solid.Vertices())}")


    results.append({
        "filename": "bucket.STEP",
        "length": bbox.xlen,
        "width": bbox.ylen,
        "height": bbox.zlen,
        "Volume": solid.Volume(),
        "surface_area": solid.Area(),
        "faces": len(solid.Faces()),
        "edges": len(solid.Edges()),
        "vertices": len(solid.Vertices())
    })

df = pd.DataFrame(results)

df.to_csv("results.csv", index=False)

print("Saved results.csv")