Images are rectangular grids of pixel values.

**Sample:** An image quantity of a majestic cat, shown here in the ImGui window display mode.

![image example]([[url.prefix]]/media/image_example.jpg)

!!! info "Floating Quantities"

    Images are _floating quantities_, which means they can be added to the scene at the root level, or added to any kind of structure.

    See the [floating quantity introduction]([[url.prefix]]/structures/floating_quantities/basics/) for more info.


**Example:**

```python
import polyscope as ps
ps.init()

# Your image data, must be populated somehow
w = 1024
h = 768

# == Add images at the root level of the scene
# try out a few of the options while we're at it

ps.add_color_image_quantity("color_img", np.zeros((h, w, 3)), enabled=True, 
                            show_fullscreen=True, show_in_camera_billboard=False, transparency=0.5)
        
ps.add_color_alpha_image_quantity("color_alpha_img", np.zeros((h, w, 4)), enabled=True, 
                                  show_in_imgui_window=True, show_in_camera_billboard=False,
                                  is_premultiplied=True, image_origin='lower_left')

ps.add_scalar_image_quantity("scalar_img", np.zeros((h, w)), enabled=True, 
                             datatype='symmetric', vminmax=(-3.,.3), cmap='reds')


# == Add images associated with a structure
# Here, a camera view, you could also use a point cloud, or a mesh, etc
cam = ps.get_camera_view("my view"); # some structure you previously registered

cam.add_color_image_quantity("color_img", np.zeros((h, w, 3)), enabled=True,
                             show_in_camera_billboard=True)
                             # when adding an image to a camera view, we can display it
                             # in the camera billboard

ps.show()
```



!!! tip "Images vs. Render Images"

    If your image happens to represent a rendering of the scene from the user's viewport (for example, from custom renderer code), check out the [Render Image]([[url.prefix]]/structures/floating_quantities/render_images/) quantity, which offers additional functionality for view-rendered images such as depth-compositing them into the scene to layer and blend with other content.


!!! tip "Camera Views"

    Image quantities get special functionality when added to `CameraView` structures: they can additionally be displayed in the camera frame, aligned with the view of the scene.



## Image Origin

When registering an image quantity, you can also specify whether the image should be interpreted such that the first row is the "top" row of the image (`'upper_left'`), or the first row is the "bottom" row of the image (`'lower_left'`). This is a confusing issue, as there are many overlapping conventions of coordinate systems and buffer layouts for images.

Most of the time, `'upper_left'` (the default) is the right choice.

---
## Scalar Image Quantity

These can be called at the root level, like `ps.add_scalar_image_quantity()`, or on a structure, like `cam_view.add_scalar_image_quantity()`.


??? func "`#!python add_scalar_image_quantity(name, values, **kwargs)`"

    Add an image of scalar values

    - `name` string, a name for the quantity
    - `values` an `HxW` numpy array, with scalar values
    
    This function also accepts optional keyword arguments listed below, which customize the appearance and behavior of the quantity.

[[% include 'common/scalar_quantity.md' %]]

---
## Color Image Quantity

These can be called at the root level, like `ps.add_color_image_quantity()`, or on a structure, like `cam_view.add_color_image_quantity()`.

??? func "`#!python add_color_image_quantity(name, values_rgb, **kwargs)`"

    Add an image of rgb color values

    - `name` string, a name for the quantity
    - `values_rgb` an `HxWx3` numpy array, with color values
    
    RGB values are interpreted in the range `[0,1]`.

??? func "`#!python add_color_alpha_image_quantity(name, values_rgba, **kwargs)`"

    Add an image of rgb color values

    - `name` string, a name for the quantity
    - `values_rgba` an `HxWx4` numpy array, with color values
    
    RGB values are interpreted in the range `[0,1]`.


By default, alpha values are interpreted to be non-premultiplied. Use the keyword argument `is_premultiplied=True` to directly pass premultiplied alpha images.

[[% include 'common/color_quantity.md' %]]


---
## Updating Images

Image pixel values can be updated in-place via `update_data()`, keeping the image resolution fixed; changing resolution is not supported (re-register with the same name instead). Passing `float32` CUDA tensors to `ScalarImageQuantity` or `ColorAlphaImageQuantity` uses direct 2D texture [GPU interop]([[url.prefix]]/features/direct_gpu_updates/). Note that CUDA–OpenGL does not support 3-channel `RGB` textures directly (so `ColorImageQuantity` falls back via a host copy)—use the 4-channel RGBA `ColorAlphaImageQuantity` (with alpha set to `1.0`) for direct zero-copy GPU updates.

```python
scalar_img.update_data(new_scalars)     # (H, W)
color_img.update_data(new_colors_rgb)   # (H, W, 3)
alpha_img.update_data(new_colors_rgba)  # (H, W, 4)
```


---
## Image Options

These options are common to all images

Keyword arguments:

  - `enabled` boolean, whether the quantity is initially enabled (note that generally only one quantitiy can be shown at a time; the most recent will be used)
  - `transparency` float, an opacity to apply to the image
  - `image_origin` string, either `upper_left` (default) or `lower_left` to give the row layout convention
  - `show_fullscreen` boolean, if enabled the image will be shown fullscreen in the Polyscope window
  - `show_in_imgui_window` boolean, if enabled the image will be shown in an ImGui window
  - `show_in_camera_billboard` boolean, if this image was added to a camera view structure, show it in the camera frame

If not specified, these optional parameters will assume a reasonable default value, or a [persistent value](../../../basics/parameters/#persistent-values) if previously set.
