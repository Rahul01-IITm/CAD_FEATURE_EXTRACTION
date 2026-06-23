import trimesh

def get_stl_features(file_path):

    mesh = trimesh.load(file_path)

    bbox = mesh.bounding_box.extents

    stl_data = {

        "length": bbox[0],
        "width": bbox[1],
        "height": bbox[2],

        "volume": mesh.volume,
        "surface_area": mesh.area,

        "faces": len(mesh.faces),
        "vertices": len(mesh.vertices),

        "is_watertight": mesh.is_watertight,
        "euler_number": mesh.euler_number
    }

    return stl_data