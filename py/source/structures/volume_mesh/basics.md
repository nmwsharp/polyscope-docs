# Volume Meshes

Visualize volumetric 3D meshes, with tetrahedral and hexahedral (cube-like) elements, or even more general prism or pyramidal elements. Meshes may be pure tet/hex/etc, or a mixture of different element types---we'll use the term *cell* to refer generically to either a tet, hex, prism or pyramid element in a volume mesh. As always, Polyscope can also handle scalar, color, or vector quantities associated with the vertices or cells of the mesh, and you can click on the mesh elements to inspect values, or use *slice planes* to inspect the internal structure.

<video width=100% autoplay muted loop>
  <source src="[[url.prefix]]/media/movies/volume_demo_compress.mp4" type="video/mp4">
  Your browser does not support the video tag.
</video>

### Registering a volume mesh
**Example**: registering a tetrahedral mesh

```python
import polyscope as ps
import numpy as np
import igl

verts, tets, _ = igl.read_mesh("my_mesh.mesh")
ps_vol = ps.register_volume_mesh("test volume mesh", verts, tets=tets)

n_vert = verts.shape[0]
n_cell = tets.shape[0]

# Add a scalar function on vertices
data_vert = np.random.rand(n_vert)
ps_vol.add_scalar_quantity("my vertex val", data_vert)

# you can also access the structure by name
ps.get_volume_mesh("test volume mesh").add_scalar_quantity("my vertex val", data_vert)

# Add a scalar function on cells (with some options set)
data_cell = np.random.rand(n_cell)
ps_vol.add_scalar_quantity("my cell val", data_cell, defined_on='cells',
                           vminmax=(-3., 3.), cmap='blues')

# Show the GUI
ps.show() 
```

Volume meshes are registered with Polyscope by passing the location of each vertex in the mesh, as well as the vertex indices for each cell. There are a few different argument variants to register meshes with tets, hexes, or a general mix of element types.

![element ordering conventions]([[url.prefix]]/media/volume_mesh_element_orderings.jpg)



???+ func "`#!python register_volume_mesh(name, vertices, tets=None, hexes=None, mixed_cells=None, enabled=None, color=None, interior_color=None, edge_color=None, edge_width=None, material=None)`"

    Add a new volume mesh structure to Polyscope.

    - `name` string, a name for the structure
    - `vertices` an `Nx3` numpy float array of vertex locations 

    The element indices are specified by some combination of the following arguments:

    - `tets` a `Tx4` numpy integer array of tetrahedra, as 0-based indices in to the vertices array
    - `hexes` a `Hx8` numpy integer array of hexahedra, as 0-based indices in to the vertices array
    - `mixed_cells` a `Mx8` numpy integer array which may contain a mix of tet, hex, prism, and pyramid elements. Each row holds 8 entries; cells with fewer than 8 vertices are right-padded with `-1`. For example, a tet row might be `[12, 9, 22, 51, -1, -1, -1, -1]`, or a pyramid row might be `[3, 7, 14, 2, 19, -1, -1, -1]`.

    You may pass in `tets`, `hexes`, or both to specify the connectivity. Alternately, `mixed_cells` may be used for any combination of cell types, including pyramids and prisms as well. However, it is not supported to specify both `tets`/`hexes` and `mixed_cells`; just pass all cells as `mixed_cells` in this case.  
    
    For the purposes of element ordering, when `tets` and `hexes` are both passed, the cells are presumed to be ordered with all tetrahedral cells coming first, then hexahedral cells.


    Additional optional keyword arguments:

    - `enabled` boolean, is the structure enabled initially
    - `color` float 3-tuple, default color values for the outside of the mesh as rgb in [0,1]
    - `interior_color` float 3-tuple, default color values for the inside of the mesh as rgb in [0,1]
    - `edge_color` float 3-tuple, default color values for edges of the mesh as rgb in [0,1] (be sure to set `edge_width` too)
    - `edge_width` float, width of edges in rendered mesh; default sets `0` to disable edges, `1` is a reasonable value to enable
    - `material` string, name of material to use for the mesh

    if not specified, these optional parameters will assume a reasonable default value, or a [persistent value](../../../basics/parameters/#persistent-values) if previously set.


---

!!! warning "No support for 2D"

    Unlike other structures, 2D volume meshes are not supported; they don't make much sense (see [2D data]([[url.prefix]]/features/2D_data)).


### Slice planes

[Slice planes]([[url.prefix]]/features/slice_planes) are particularly useful for inspecting the internal structure of a volume mesh, as shown in the demo video at the top. Slice planes can be manipulated programmatically or manually in the GUI; see the slice plane documentation for more details.

Slice planes have [special functionality]([[url.prefix]]/features/slice_planes/#inspecting-volume-meshes) for volume mesh vertex values---they can _inspect_ quantities on volume meshes and render them on the interior of the volume. See the slice plane documentation for details.


### Updates and Animation

The locations of the vertices in a volume mesh can be updated in-place with `update_vertex_positions(newPositions)`. All quantities, active level-sets, and inspecting slice planes refresh automatically. Changing connectivity or element counts is not supported; re-register with the same name if topology changes.

Direct GPU updates are also possible by passing [CUDA-resident GPU arrays]([[url.prefix]]/features/direct_gpu_updates/) directly to this function. Note that standard rendering stays on the GPU, while active level-sets and inspecting slice planes incur a CPU readback.

```python
ps_vol.update_vertex_positions(new_verts)
scalar_q.update_data(new_values)
```

??? func "`#!python VolumeMesh.update_vertex_positions(newPos)`"

    Update the vertex positions in a volume mesh structure. `newPos` must be valid input to initially construct the vertex positions, with the same number of vertices.

### Index labels

To debug indexing, label the vertex and cell indices in the scene with `add_vertex_index_labels()` and `add_cell_index_labels()`. This is also available in the "Index Labels" submenu in the UI. See [Annotations]([[url.prefix]]/features/messages/#integer-labels) for options.

![index labels]([[url.prefix]]/media/index_labels_volume_mesh.jpg){ width="300" style="display: block; margin: 0 auto;" }

**Example:**
```python
mesh = ps.register_volume_mesh("mesh", verts, tets=tets)
mesh.add_vertex_index_labels()
mesh.add_cell_index_labels(size=1.5, background_color=(0., 0., 0., 0.))
```

### Options

Options control the appearance of the mesh. These options can also be passed as keyword arguments to the initial `register_volume_mesh()`, as noted above.  See [structure management]([[url.prefix]]/structures/structure_management/#structure-options) for options common to all structures such as enabling/disabling, transforms, and transparency.

**Parameter** | **Meaning** | **Getter** | **Setter** | **Persistent?**
--- | --- | --- | --- | ---
color | the color of the outside of the volume | `#!python get_color()` | `#!python set_color(val)` | [yes]([[url.prefix]]/basics/parameters/#persistent-values)
interior color | the color of the inside of the volume | `#!python get_interior_color()` | `#!python set_interior_color(val)` | [yes]([[url.prefix]]/basics/parameters/#persistent-values)
edge color | the color of the edges of the mesh | `#!python get_edge_color()` | `#!python set_edge_color(val)` | [yes]([[url.prefix]]/basics/parameters/#persistent-values)
edge width | how thick to draw mesh edges, use `0.` to disable and `1.` for reasonable edges | `#!python get_edge_width()` | `#!python set_edge_width(val)` | [yes]([[url.prefix]]/basics/parameters/#persistent-values)
material | what [material]([[url.prefix]]/features/materials) to use | `#!python get_material()` | `#!python set_material(name)` | [yes]([[url.prefix]]/basics/parameters/#persistent-values) |

**Example**: set options which affect the appearance of the mesh
```python
import numpy as np
import polyscope as ps

# a simple inline mesh
verts = np.array([
    [0, 0, 0],
    [1, 0, 0],
    [1, 1, 0],
    [0, 1, 0],
    [0, 0, 1],
    [1, 0, 1],
    [1, 1, 1],
    [0, 1, 1],
    [1, 1, 1.5]
])
cells = np.array([
  [0, 1, 2, 3, 4, 5, 6, 7],
  [7, 5, 6, 8, -1, -1, -1, -1],
])
ps_vol = ps.register_volume_mesh("test volume mesh", verts, mixed_cells=cells)

ps_vol.set_enabled(False) # disable
ps_vol.set_enabled() # default is true

ps_vol.set_color((0.3, 0.6, 0.8)) # rgb triple on [0,1]
ps_vol.set_interior_color((0.4, 0.7, 0.9))
ps_vol.set_edge_color((0.8, 0.8, 0.8)) 
ps_vol.set_edge_width(1.0)
ps_vol.set_material("wax")
ps_vol.set_transparency(0.5)

# alternately:
ps.register_volume_mesh("test volume mesh 2", verts, mixed_cells=cells, enabled=False, 
                         color=(1., 0., 0.), interior_color=(0., 1., 0.),
                         edge_color=((0.8, 0.8, 0.8)), edge_width=1.0, 
                         material='candy', transparency=0.5)

ps.show()
```
