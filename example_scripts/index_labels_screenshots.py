"""
Generates the small screenshots of index labels used in the docs, one per structure type.

usage: python index_labels_screenshots.py out_dir
"""

import sys
import numpy as np
from PIL import Image, ImageChops
import polyscope as ps

out_dir = sys.argv[1] if len(sys.argv) > 1 else "."

ps.init()
ps.set_ground_plane_mode("none")
ps.set_window_size(600, 400)
ps.set_up_dir("y_up")


def shot(name, center=(0, 0, 0), dist=3.0, dir=(1.0, 0.7, 1.4)):
    d = np.array(dir) / np.linalg.norm(dir)
    ps.look_at(np.array(center) + dist * d, center)
    path = f"{out_dir}/{name}.jpg"
    ps.screenshot(path, transparent_bg=False, include_UI=False)

    # crop to the content, with a margin
    img = Image.open(path).convert("RGB")
    box = ImageChops.difference(img, Image.new("RGB", img.size, (255, 255, 255))).getbbox()
    margin = 30
    box = (max(box[0] - margin, 0), max(box[1] - margin, 0), min(box[2] + margin, img.width), min(box[3] + margin, img.height))
    img.crop(box).save(path, quality=92)
    ps.remove_all_structures()


# A jittered grid of points
rng = np.random.default_rng(3)
gx, gz = np.meshgrid(np.linspace(-1, 1, 7), np.linspace(-0.8, 0.8, 5))
xz = np.stack([gx.ravel(), gz.ravel()], axis=1) + rng.uniform(-0.07, 0.07, size=(35, 2))
pts = np.stack([xz[:, 0], 0.25 * np.sin(3 * xz[:, 0]) * np.cos(2 * xz[:, 1]), xz[:, 1]], axis=1)
ps.register_point_cloud("points", pts, radius=0.03, color=(0.25, 0.45, 0.85)).add_index_labels(size=0.6)
ps.set_ground_plane_mode("shadow_only")  # show the shadows of the points
ps.set_ground_plane_height_factor(0.15)
shot("index_labels_point_cloud", center=(0, -0.1, 0), dist=4.0, dir=(0.3, 0.6, 1.0))
ps.set_ground_plane_mode("none")

# A small triangulated patch
n = 3
verts = np.array([[x, 0.15 * np.sin(3 * x + 2 * z), z] for x in np.linspace(-1, 1, n + 1) for z in np.linspace(-1, 1, n + 1)])
faces = []
for i in range(n):
    for j in range(n):
        a = i * (n + 1) + j
        b, c, d = a + 1, a + n + 1, a + n + 2
        faces += [[a, c, b], [b, c, d]]
mesh = ps.register_surface_mesh("mesh", verts, np.array(faces), color=(0.8, 0.8, 0.85))
mesh.set_edge_width(1.0)
mesh.add_vertex_index_labels()
mesh.add_face_index_labels()
shot("index_labels_surface_mesh", center=(0, 0, 0.1), dist=3.6, dir=(0.4, 1.3, 0.9))

# A curve network loop
n_nodes = 14
t = np.linspace(0, 2 * np.pi, n_nodes + 1)[:-1]
nodes = np.stack([np.cos(t), 0.3 * np.sin(3 * t), np.sin(t)], axis=1)
edges = np.stack([np.arange(n_nodes), (np.arange(n_nodes) + 1) % n_nodes], axis=1)
net = ps.register_curve_network("network", nodes, edges, radius=0.008, color=(0.25, 0.45, 0.85))
net.add_node_index_labels(size=0.6, background_color=(0.1, 0.1, 0.1, 0.85))
net.add_edge_index_labels(size=0.6, background_color=(0.1, 0.1, 0.1, 0.85))
ps.set_ground_plane_mode("shadow_only")
ps.set_ground_plane_height_factor(0.15)
shot("index_labels_curve_network", center=(0, -0.1, 0), dist=3.6, dir=(0.6, 0.7, 1.0))
ps.set_ground_plane_mode("none")

# A few tetrahedra
vv = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 1], [1.0, 1, 0], [0, 1, 1]], dtype=float)
tets = np.array([[0, 1, 2, 3], [1, 2, 3, 4], [1, 2, 5, 4], [2, 3, 6, 4]])
vm = ps.register_volume_mesh("tets", vv, tets=tets, color=(0.8, 0.8, 0.85))
vm.add_vertex_index_labels()
vm.add_cell_index_labels()
shot("index_labels_volume_mesh", center=(0.5, 0.5, 0.5), dist=3.2)

# A few grid cells
cells = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [2, 1, 0], [2, 1, 1], [0, 0, 1]])
grid = ps.register_sparse_volume_grid("grid", (0.0, 0.0, 0.0), (0.5, 0.5, 0.5), cells, color=(0.8, 0.8, 0.85))
grid.add_cell_index_labels()
shot("index_labels_sparse_volume_grid", center=(0.5, 0.3, 0.3), dist=3.0, dir=(0.6, 0.9, 1.4))
