# Direct GPU Updates

If your simulation, ML model, or renderer already produces data on the GPU (PyTorch, JAX, Warp, etc.), you can pass CUDA-resident arrays directly to Polyscope's `update_*()` methods. Polyscope copies them directly into its OpenGL buffers on-device—avoiding a GPU → CPU → GPU round-trip every frame.

!!! tip "CPU updates are already pretty fast"

    You only need GPU interop if your data already lives on the GPU and CPU transfers are a bottleneck. Standard NumPy in-place updates (`update_vertex_positions()`, `update_points()`, `update_mesh()`, `quantity.update_data()`, etc.)--and even re-registering small-to-medium structures in a tight loop--are already fast enough for most interactive applications. See the **Updates and Animation** section on each structure's page for standard update options.

## CUDA–OpenGL Interop

Polyscope includes a **zero-dependency** CUDA–OpenGL interop backend: it loads the CUDA Driver API via `ctypes` and accepts any contiguous GPU array exposing `__cuda_array_interface__` or `__dlpack__` (including PyTorch, CuPy, JAX, Numba, and Warp).

Just pass your GPU array directly to any `update_*()` method. Initial `register_*()` / `add_*()` calls also accept GPU arrays, although initial construction often requires a CPU roundtrip; only the `update_*()` methods allow for true zero-copy GPU updates.

**Example:** updating a point cloud and scalar quantity directly from PyTorch CUDA tensors
```python
import polyscope as ps
import torch

ps.init()

pos = torch.randn(1_000_000, 3, dtype=torch.float32, device="cuda")
vals = torch.linalg.norm(pos, dim=-1)

cloud = ps.register_point_cloud("particles", pos)
q = cloud.add_scalar_quantity("speed", vals, enabled=True)
cloud.reserve_point_capacity(5_000_000)  # optional: reserve capacity to avoid reallocations
q.reserve_capacity(5_000_000)

while not ps.window_requests_close():
    # Direct GPU -> OpenGL copy (no CPU round-trip)
    new_pos = step_simulation_on_gpu()   # contiguous (N, 3) float32 CUDA tensor
    new_vals = torch.linalg.norm(new_pos, dim=-1)
    cloud.update_points(new_pos)
    q.update_data(new_vals)

    ps.frame_tick()
```

## Limitations & Gotchas

!!! note "Per-buffer overhead"

    Mapping a CUDA–OpenGL resource incurs a constant synchronization overhead of roughly **0.1–1.0 ms** per buffer on typical machines. Direct GPU updates are therefore most worthwhile for a handful of large buffers (e.g., dense point clouds, meshes, or full-resolution images), rather than hundreds of tiny structures.

- **Platform support**: Direct CUDA–OpenGL interop requires OpenGL to run on the NVIDIA driver (native Linux or native Windows). If direct GPU interop fails (for example on unsupported OpenGL contexts such as WSL2 / Mesa D3D12 or software Mesa), Polyscope prints a one-time warning and falls back to copying GPU arrays through the CPU.
- **Dtype & layout**: Direct GPU copies require contiguous `float32` arrays for floating-point buffers (`int32` or `uint32` for index/integer buffers).
- **Keeping quantities in sync**: If you resize a dynamic structure (`PointCloud`, `CurveNetwork`, `SimpleTriangleMesh`, `SparseVolumeGrid`) on-device, also update any attached quantities via `update_data()` to match the new count before drawing.
- **2D & 3D textures**: CUDA–OpenGL image interop supports 1- and 4-channel float textures directly (`ScalarImageQuantity`, `ColorAlphaImageQuantity`, render-image depths/scalars/raw-RGBA, `SurfaceMesh` scalar textures, and `VolumeGrid.update_data_zyx()`). CUDA–OpenGL does _not_ support 3-channel `RGB` textures directly (`ColorImageQuantity`, `SurfaceMesh` color textures, render-image normals/RGB), so those (as well as `VolumeGrid.update_data()`, which transposes axes) automatically fall back through a host copy—for direct zero-copy GPU color image updates, use the 4-channel RGBA variants (`ColorAlphaImageQuantity` or `RawColorAlphaRenderImageQuantity`, with alpha set to `1.0`) instead.
- **Custom / non-CUDA backends**: Advanced users with custom linking requirements or non-CUDA GPU platforms (such as ROCm/HIP) can override the interop callback table via `ps.set_device_interop_funcs(func_dict)` (see `polyscope/device_interop.py` for the expected callback keys).
- A few structures place additional requirements for on-GPU updates, or incur CPU round-trips for certain features:
    - **SurfaceMesh**: Updating vertex count or connectivity is not supported, only vertex positions. Use [`SimpleTriangleMesh`]([[url.prefix]]/structures/surface_mesh/simple_triangle_mesh/) instead for updates to connectivity.
    - **SurfaceMesh**: Flat shading, face normals, and face centers stay on GPU, but smooth shading (`vertexNormals`) and tangent-space vector quantities read back vertex positions to CPU.
    - **CurveNetwork**: Updating edge scalar/color quantities triggers a readback to the CPU.
    - **VolumeMesh**: Updating vertex count or connectivity is not supported, only vertex positions.
    - **VolumeMesh**: Standard rendering stays on GPU, but active level-sets and inspecting slice planes read back vertex positions / vertex quantities to CPU.
    - **VolumeGrid**: OpenGL 3D textures expect `(dimZ, dimY, dimX)` C-contiguous layout—use `VolumeGridScalarQuantity.update_data_zyx()` for direct on-device updates. Grid cube rendering stays on GPU, but isosurface extraction (marching cubes) runs on CPU and reads back the 3D texture.
    - **SparseVolumeGrid**: If any per-node quantities or indices are used, occupied-cell updates trigger a readback to the CPU.
