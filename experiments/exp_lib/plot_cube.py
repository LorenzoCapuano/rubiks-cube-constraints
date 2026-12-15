import numpy as np
import pyvista as pv

def get_face_definitions(size=1.0):
    h = size / 2.0
    return {
        3: {"origin": np.array([-h, -h,  h]), "col_dir": np.array([ 1,  0,  0]), "row_dir": np.array([ 0,  0, -1]), "normal": np.array([ 0, -1,  0])},  # Front
        2: {"origin": np.array([ h, -h,  h]), "col_dir": np.array([ 0,  1,  0]), "row_dir": np.array([ 0,  0, -1]), "normal": np.array([ 1,  0,  0])},  # Right
        1: {"origin": np.array([ h,  h,  h]), "col_dir": np.array([-1,  0,  0]), "row_dir": np.array([ 0,  0, -1]), "normal": np.array([ 0,  1,  0])},  # Back
        4: {"origin": np.array([-h,  h,  h]), "col_dir": np.array([ 0, -1,  0]), "row_dir": np.array([ 0,  0, -1]), "normal": np.array([-1,  0,  0])},  # Left
        0: {"origin": np.array([-h,  h,  h]), "col_dir": np.array([ 1,  0,  0]), "row_dir": np.array([ 0, -1,  0]), "normal": np.array([ 0,  0,  1])},  # Up
        5: {"origin": np.array([-h, -h, -h]), "col_dir": np.array([ 1,  0,  0]), "row_dir": np.array([ 0,  1,  0]), "normal": np.array([ 0,  0, -1])},  # Down
    }

def plot_cube(N, colors_list, size=3.0, show_indices=True, window_size = None):

    list_index = range(54)
    mapping = {}

    k = 0
    for face in range(6):
        for r in range(N):
            for c in range(N):
                mapping[(face, r, c)] = list_index[k]
                k+=1

    if len(colors_list) < 6 * N * N:
        raise ValueError(f"colors_list needs at least {6 * N * N} colors, got {len(colors_list)}.")

    face_defs = get_face_definitions(size)
    step = size / N

    vertices = []
    faces = []
    cell_rgb = []
    label_points = []
    label_texts = []

    v_idx = 0
    for face_id, f in face_defs.items():
        for row in range(N):
            for col in range(N):
                p0 = f["origin"] + col * step * f["col_dir"] + row * step * f["row_dir"]
                p1 = p0 + step * f["col_dir"]
                p2 = p1 + step * f["row_dir"]
                p3 = p0 + step * f["row_dir"]

                vertices.extend([p0, p1, p2, p3])
                faces.extend([4, v_idx, v_idx + 1, v_idx + 2, v_idx + 3])
                v_idx += 4

                color_idx = int(mapping[face_id, row, col])
                cell_rgb.append(pv.Color(colors_list[color_idx]).int_rgb)
                
                center = (p0 + p2) / 2.0 + 0.01 * step * f["normal"]
                label_points.append(center)
                label_texts.append(str(color_idx))

    mesh = pv.PolyData(np.array(vertices), np.array(faces))
    mesh.cell_data["colors"] = np.array(cell_rgb, dtype=np.uint8)

    plotter = pv.Plotter()
    if (window_size is not None):
        plotter = pv.Plotter(window_size=window_size)

    plotter.add_mesh(
        mesh,
        scalars="colors",
        rgb=True,
        preference="cell",
        show_edges=True,
        edge_color="black",
        line_width=2,
    )

    if show_indices:
        plotter.add_point_labels(
            np.array(label_points),
            label_texts,
            font_size=14,
            text_color="black",
            show_points=False,
            shape=None,
            always_visible=False,
        )

    #plotter.add_axes()
    plotter.show()