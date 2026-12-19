Integer labels draw whole number values at specified locations in 3D space. They are useful for debugging indexing or showing other integer data. Though they are restricted to (signed) integer values only, these labels are highly efficient, and drawing thousands to millions of labels is feasible, if desired. Many structures have helpers for adding integer labels to their elements, such as `add_vertex_index_labels()` on a surface mesh.

![integer labels on a mesh]([[url.prefix]]/media/index_labels_surface_mesh.jpg){ width="450" style="display: block; margin: 0 auto;" }

```python
# label arbitrary positions with integers
ps.add_integer_label_quantity("ids", positions, values, color=(1, 0, 0), size=1.5)

# label the vertices and faces of a mesh with their indices
mesh = ps.register_surface_mesh("mesh", verts, faces)
mesh.add_vertex_index_labels()
```

??? func "`#!python add_integer_label_quantity(name, positions, values, enabled=None, color=None, background_color=None, size=None)`"

    Draw the integer `values[i]` at `positions[i]`, for an `[N,3]` array of positions and a length-`N` array of integers. Also available as `structure.add_integer_label_quantity(...)` on any structure.

    Options:

    - `color` RGB color of the numbers
    - `background_color` RGBA color of the box behind each number (alpha 0 for none)
    - `size` multiplier on the default UI font size
    - `enabled` whether the labels are shown

### Updating

Explicit integer label quantities support in-place updates from NumPy-like arrays or [CUDA-resident GPU arrays]([[url.prefix]]/features/direct_gpu_updates/), including changing the number of labels. Index label quantities automatically track updates to their parent structure's element positions and count.

```python
q.update_positions(moved_positions) # fixed label count
q.update_values(new_values)         # fixed label count

q.reserve_capacity(500_000)         # optional, to avoid later allocations
q.update_data(new_positions, new_values) # can be a different number of labels
```
