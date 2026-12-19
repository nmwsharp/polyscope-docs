Integer labels draw whole number values at specified locations in 3D space in the rendered scene. They are useful for debugging indexing or showing other integer data. Though they are restricted to (signed) integer values only, these labels are highly efficient, and drawing thousands to millions of labels is feasible, if desired. Many structures have helpers for adding integer labels to their elements, such as `addVertexIndexLabels()` on a surface mesh.

![integer labels on a mesh]([[url.prefix]]/media/index_labels_surface_mesh.jpg){ width="450" style="display: block; margin: 0 auto;" }

```cpp
// label arbitrary positions with integers
polyscope::addIntegerLabelQuantity("ids", positions, values)->setColor({1.f, 0.f, 0.f})->setSize(1.5f);

// label the vertices of a mesh with their indices
polyscope::SurfaceMesh* mesh = polyscope::registerSurfaceMesh("mesh", verts, faces);
mesh->addVertexIndexLabels();
```

??? func "`#!cpp IntegerLabelQuantity* polyscope::addIntegerLabelQuantity(std::string name, const P& positions, const V& values)`"

    Draw the integer `values[i]` at `positions[i]`, for a list of 3D positions and an equally-sized list of integers. Also available as `structure->addIntegerLabelQuantity(...)` on any structure.

    Options, set on the returned quantity:

    - `setColor(glm::vec3)` color of the numbers
    - `setBackgroundColor(glm::vec4)` RGBA color of the box behind each number (alpha 0 for none)
    - `setSize(float)` multiplier on the default UI font size
    - `setEnabled(bool)` whether the labels are shown

### Updating

Explicit integer label quantities support in-place updates, including changing the number of labels. Direct on-GPU updates are also possible via [CUDA interop]([[url.prefix]]/features/direct_gpu_updates/) on `q->positions` and `q->values`. Index label quantities (`IndexLabelQuantity`) automatically track updates to their parent structure's element positions and count.

```cpp
q->updatePositions(movedPositions); // fixed label count
q->updateValues(newValues);         // fixed label count

q->reserveCapacity(500000);         // optional, to avoid later allocations
q->updateData(newPositions, newValues); // can be a different number of labels
```
