# Point Clouds

Point clouds are one of the core structures in Polyscope. In addition to simply displaying the points, Polyscope can show any number of scalar, vector, or color quantities associated with the points.

As always, try clicking on a point to see the data associated with that point.

![point_cloud_demo](../../media/point_cloud_demo.gif)

### Registering a point cloud

Example: a point cloud of random points
```python
import numpy as np
import polyscope as ps
ps.init()

# generate some points
points = np.random.rand(100, 3)

# visualize!
ps_cloud = ps.register_point_cloud("my points", points)
ps.show()

# with some options
ps_cloud_opt = ps.register_point_cloud("my points", points, 
                                       radius=0.02, point_render_mode='quad')
ps.show()
```

???+ func "`#!python register_point_cloud(name, points, enabled=None, radius=None, point_render_mode=None, color=None, material=None)`"

    Add a new point cloud structure to Polyscope.

    - `name` is the name for the structure, as a string
    - `points` is an `N x 3` numpy array of point locations

    Additional optional keyword arguments:

    - `enabled` boolean, is the structure enabled initially
    - `radius` float, a size for the points relative to the scene length scale (use `set_radius(val, relative=False)` for absolute units)
    - `color` float 3-tuple, default color values for the points as rgb in [0,1]
    - `material` string, name of material to use for cloud

    if not specified, these optional parameters will assume a reasonable default value, or a [persistent value](../../../basics/parameters/#persistent-values) if previously set.
    
    2D point clouds are also supported, see [2D data](../../../features/2D_data).


As with all structures, there is also `get_point_cloud("name")`, `has_point_cloud("name")`, and `remove_point_cloud("name")`.


### Adjusting the point radius

Set the radius of the points with `PointCloud.set_radius(newRad)`, or in the constructor. By default, the radius is a [relative value]([[url.prefix]]/basics/parameters/#scaled-values) which gets scaled by the content in the scene, so for example a default of `0.02` will always be a reasonable size no matter what the scale of the content in your scene is. Or, set `relative=False` to set an absolute radius in world units.

??? func "`#!python PointCloud.set_radius(newVal, relative=True)`"

    Update the radius for points in the point cloud.

    By default the radius is interpreted as a relative value, setting `relative=False` will treat is as an absolute length in world units.

To set a variable radius which is different for each point in the point cloud, see the [variable radius page]([[url.prefix]]/structures/point_cloud/variable_radius/).


### Point render mode

By default, Polyscope renders point clouds with a sphere for each point. However, for large point clouds (for instance, > 500,000 points, or on low-end hardware), this sphere rendering may become prohibitively expensive and lead to a laggy interface. As an alternative, points can be rendered as a small quad per-point, which is more efficient (for instance, it renders in real-time with 20,000,000+ points on my mid-range GPU).

![point render mode diagram](../../media/point_render_mode_diagram.jpg)

The point render mode setting specifies which style is used:

- `sphere` a small sphere is drawn for each point (default)
- `quad` a small quad is drawn for each point

??? func "`#!python PointCloud.set_point_render_mode(newVal)`"

    Set the the rendering method used to draw each point. Pass the string name of the style to use. One of `'sphere'` (default) or `'quad'`.

    As usual, this can also be set as a keyword argument when the point cloud is registered, like `#!python register_point_cloud('my points', data, point_render_mode='quad')`.

    There is also a corresponding `get_point_render_mode()`.


### Updates and Animation

An existing point cloud structure can be updated in-place to set new point positions, or even change the number of points. When changing the point count, you must also update any attached quantities via their `update_data()` function to match the new point cloud size before drawing.

Direct GPU updates are also possible by passing [CUDA-resident GPU arrays]([[url.prefix]]/features/direct_gpu_updates/) directly to these functions.

```python
ps_cloud.update_point_positions(moved_points) # update positions

ps_cloud.reserve_point_capacity(500_000) # optional, to avoid later allocations
ps_cloud.update_points(new_points)       # can be different number of points
```

??? func "`#!python PointCloud.update_point_positions(newPos)`"

    Update the point positions in-place, keeping the point count fixed.

??? func "`#!python PointCloud.update_points(points)`"

    Update the point positions, allowing the number of points to grow, shrink, or become empty. Buffers use amortized doubling internally; call `reserve_point_capacity()` beforehand to avoid reallocations.

??? func "`#!python PointCloud.reserve_point_capacity(n)`"

    Pre-allocate capacity for at least `n` points so subsequent `update_points()` calls within that bound do not reallocate.


### Index labels

To debug indexing, label the point indices in the scene with `add_index_labels()`. This is also available in the "Index Labels" submenu in the UI. See [Annotations]([[url.prefix]]/features/messages/#integer-labels) for options.

![index labels]([[url.prefix]]/media/index_labels_point_cloud.jpg){ width="450" style="display: block; margin: 0 auto;" }

**Example:**
```python
cloud = ps.register_point_cloud("points", points)
cloud.add_index_labels(size=0.6)
```

### Options

Options control the appearance of the cloud. These options can also be passed as keyword arguments to the initial `register_point_cloud()`, as noted above.  See [structure management]([[url.prefix]]/structures/structure_management/#structure-options) for options common to all structures such as enabling/disabling, transforms, and transparency.


**Parameter** | **Meaning** | **Getter** | **Setter** | **Persistent?**
--- | --- | --- | --- | ---
point radius | size of rendered points | `#!python get_radius()` | `#!python set_radius(newVal, relative=True)` | [yes](../../../basics/parameters/#persistent-values) |
point color | default color for points | `#!python get_color()` | `#!python set_color(newVal)` | [yes](../../../basics/parameters/#persistent-values) |
point render mode | how to draw points | `#!python get_point_render_mode()` | `#!python set_point_render_mode(newVal)` | [yes](../../../basics/parameters/#persistent-values) |
material | material for point | `#!python get_material()` | `#!python set_material(newVal)` | [yes](../../../basics/parameters/#persistent-values) |


Example: set options which affect the appearance of the point cloud
```python
cloud = polyscope.register_point_cloud("my points", points)

cloud.set_enabled(False) # disable
cloud.set_enabled() # default is true

cloud.set_radius(0.02) # radius is relative to a scene length scale by default
cloud.set_radius(1.7, relative=False) # radius in absolute world units

cloud.set_color((0.3, 0.6, 0.8)) # rgb triple on [0,1]
cloud.set_material("candy")
cloud.set_transparency(0.5)

# alternately:
ps.register_point_cloud("my points 2", points, enabled=False, material='candy',
                        radius=0.02, color=(1., 0., 0.)
                        transparency=0.5)
```
