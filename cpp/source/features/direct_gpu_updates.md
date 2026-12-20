# Direct GPU Updates

If your simulation, renderer, or compute pipeline already produces data on the GPU with CUDA, Polyscope can update its OpenGL render buffers directly on-device—avoiding a GPU → CPU → GPU round-trip every frame.

!!! tip "CPU updates are already pretty fast"

    You only need GPU interop if your data already lives on the GPU and CPU transfers are a bottleneck. Standard CPU in-place updates (`updateVertexPositions()`, `updatePoints()`, `updateMesh()`, `quantity->updateData()`, etc.)--and even re-registering small-to-medium structures in a tight loop--are already fast enough for most interactive applications. See the **Updates and Animation** section on each structure's page for standard update options.

## CUDA–OpenGL Interop (`polyscope/cuda_interop.h`)

Polyscope stores structure and quantity data in `render::ManagedBuffer<T>` members (such as `cloud->points`, `mesh->vertices`, `mesh->faces`, `scalarQ->values`, `colorQ->colors`, etc.). To update them directly from CUDA, include the opt-in, header-only helper `polyscope/cuda_interop.h` in your `.cu` translation units and link against `CUDA::cudart`. Polyscope itself has no build dependency on CUDA; you must include the optional header and configure your build to compile it.

**Example:** copying from existing CUDA device pointers
```cpp
#include "polyscope/point_cloud.h"
#include "polyscope/cuda_interop.h"

polyscope::init();

// Initial registration
polyscope::PointCloud* cloud = polyscope::registerPointCloud("particles", initPoints);
auto* scalarQ = cloud->addScalarQuantity("speed", initSpeeds);
cloud->reservePointCapacity(maxPoints); // optional: reserve capacity to avoid reallocations
scalarQ->reserveCapacity(maxPoints);

while (!polyscope::windowRequestsClose()) {
  // Run your GPU simulation, producing device pointers `float3* dPos`, `float* dSpeed`
  stepSimulationOnGPU(&dPos, &dSpeed, &currCount);

  // Direct GPU -> OpenGL copy (no CPU round-trip)
  polyscope::cuda::updateBuffer(cloud->points, dPos, currCount);
  polyscope::cuda::updateBuffer(scalarQ->values, dSpeed, currCount);

  polyscope::frameTick();
}
```

**Example:** writing directly into Polyscope's VBO from a CUDA kernel (zero-copy)
```cpp
{
  // Maps the OpenGL VBO for writing; automatically unmaps + marks updated on scope exit
  auto pos = polyscope::cuda::mapBuffer<float3>(cloud->points, currCount);
  integrateKernel<<<blocks, threads>>>(pos.data(), pos.size(), dt);
}
```

### Helpers (`namespace polyscope::cuda`)

??? func "`#!cpp void updateBuffer(render::ManagedBuffer<T>& buf, const DevT* dPtr, size_t count, cudaStream_t stream = 0)`"

    Asynchronous device-to-device copy from a CUDA pointer into an attribute or 2D/3D texture `ManagedBuffer`. For resizable attribute buffers (`PointCloud`, `CurveNetwork`, `SimpleTriangleMesh`, `SparseVolumeGrid`, `IntegerLabelQuantity`, and their quantities), passing a new `count` resizes the buffer in-place (reallocating only if it exceeds capacity). Also accepts `const void*`.

    OpenGL–CUDA resource registrations are cached internally and automatically invalidated before buffer reallocation or destruction.

??? func "`#!cpp MappedBuffer<DevT> mapBuffer<DevT>(render::ManagedBuffer<T>& buf[, size_t newSize], cudaStream_t stream = 0)`"

    RAII wrapper that maps an attribute `ManagedBuffer`'s OpenGL VBO as a read/write CUDA device pointer (`mapped.data()`, `mapped.size()`). Unmaps and marks the buffer updated on scope exit (or on `mapped.unmap()`).

??? func "`#!cpp MappedTexture2D mapTexture2D(render::ManagedBuffer<T>& buf, cudaStream_t stream = 0)`"

    RAII wrapper mapping a 2D texture `ManagedBuffer` as a `cudaArray_t` / `cudaSurfaceObject_t` (`mapped.array()`, `mapped.surface()`, `mapped.width()`, `mapped.height()`) for direct kernel writes.

## Limitations & Gotchas

!!! note "Per-buffer overhead"

    Mapping a CUDA–OpenGL resource incurs a constant synchronization overhead of roughly **0.1–1.0 ms** per buffer on typical machines. Direct GPU updates are therefore most worthwhile for a handful of large buffers (e.g., dense point clouds, meshes, or full-resolution images), rather than hundreds of tiny structures.

- **Platform support**: CUDA–OpenGL interop requires OpenGL to run on the NVIDIA driver (native Linux or native Windows). It is not supported under WSL2 (where OpenGL runs via Mesa D3D12) or on headless Mesa software contexts.
- **Keeping quantities in sync**: If you resize a dynamic structure's buffer on-device, also update any attached quantity buffers to the new count before drawing.
- **Texture formats**: 2D and 3D texture interop supports 1-, 2-, and 4-channel float formats (`R32F`, `RGBA32F`), covering `ScalarImageQuantity`, `ColorAlphaImageQuantity`, render-image `depths` / `values` / raw-RGBA `colors`, `SurfaceMesh` scalar textures, and `VolumeGrid` scalars. CUDA–OpenGL does _not_ support 3-channel `RGB32F` textures directly (such as `ColorImageQuantity`, `SurfaceMesh` color textures, or render-image normals/RGB)—for direct GPU color image updates, use the 4-channel RGBA variants (`ColorAlphaImageQuantity` or `RawColorAlphaRenderImageQuantity`, with alpha set to `1.0`) instead.
- A few structures place additional requirements for on-GPU updates, or incur CPU round-trips for certain features:
    - **SurfaceMesh**: Updating vertex count or connectivity is not supported, only vertex positions. Use [`SimpleTriangleMesh`]([[url.prefix]]/structures/surface_mesh/simple_triangle_mesh/) instead for updates to connectivity.
    - **SurfaceMesh**: Flat shading, face normals, and face centers stay on GPU, but smooth shading (`vertexNormals`) and tangent-space vector quantities read back `vertexPositions` to CPU.
    - **CurveNetwork**: Updating edge scalar/color quantities triggers a readback to the CPU.
    - **CurveNetwork**: If using helper edge presets like the line/loop constructors, after updating `nodePositions` on-device you should call `setEdgesLine()`, `setEdgesLoop()`, or `setEdgesSegments()` to rebuild preset connectivity on the GPU. 
    - **VolumeMesh**: Updating vertex count or connectivity is not supported, only vertex positions.
    - **VolumeMesh**: Standard rendering stays on GPU, but active level-sets and inspecting slice planes read back `vertexPositions` / vertex quantities to CPU.
    - **VolumeGrid**: Grid cube rendering stays on GPU, but isosurface extraction (marching cubes) runs on CPU and reads back the 3D texture.
    - **SparseVolumeGrid**: If any per-node quantities or indices are used, cell index updates trigger a readback to the CPU.
