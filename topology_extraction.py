def get_topology_info(solid):

    face_counts = {}

    for face in solid.Faces():
        face_type = face.geomType()

        face_counts[face_type] = (
            face_counts.get(face_type, 0) + 1
        )

    topology_data = {
        "plane_faces": face_counts.get("PLANE", 0),
        "cylinder_faces" : face_counts.get("CYLINDER", 0),
        "cone_faces" : face_counts.get("CONE", 0),
        "sphere_faces" : face_counts.get("SPHERE", 0),
        "bspline_faces" : face_counts.get("BSPLINE", 0)

    }

    topology_data["estimated_holes"] = (
        topology_data["cylinder_faces"]
    )

    return topology_data
