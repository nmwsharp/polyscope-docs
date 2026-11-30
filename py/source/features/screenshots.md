Polyscope includes simple functionality for saving screenshots from the current camera view to disk. The ImGui interface windows are hidden in screenshots by default, but [they can be included]([[url.prefix]]/features/screenshots/#screenshots-with-the-ui).

Screenshots can be taken manually by pressing the `[screenshot]` button in the options GUI window, or programmatically using the functions below. Clicking the GUI button generates a numbered screenshot file in the current directory; the arrow to the side of the button can be used to adjust the file format, transparency, and whether the UI is included.

It is **not** necessary to call `show()` before taking screenshots. You can set up your scene and programmatically [configure the camera view]([[url.prefix]]/basics/camera_controls), then call `screenshot()` to save a rendered image to disk, all without any user interaction.

**Example:** Register a mesh, position the camera, and take a screenshot
```python
import polyscope as ps

# Initialize
ps.init()

# Register a mesh
verts = # ... your data ...
faces = # ... your data ...
ps_mesh = ps.register_surface_mesh("my mesh", verts, faces)

# Position the camera
ps.look_at((0., 0., 5.), (1., 1., 1.))

# Adjust some screenshot default settings if you'd like
ps.set_screenshot_extension(".jpg")

# Take a screenshot
# It will be written to your current directory as screenshot_000000.jpg, etc
ps.screenshot()

# Set some options and save a named screenshot
ps.screenshot("my_scene.jpg", transparent_bg=False)

# Get the screenshot image as a numpy array
img = ps.screenshot_to_buffer(transparent_bg=False)
```

## Screenshots with the UI

The `include_UI` argument can be used to include the ImGui panels in a screenshot. Because Polyscope uses ImGui's immediate-mode UI, capturing the UI is surprisingly complicated, and comes with some restrictions. In particular: it cannot be performed while the UI is already being built, and it requires invoking your callback additional times, which may have side effects. Both are explained in more detail below.

When `screenshot()` is called outside of a frame, such as between calls to [`frame_tick()`]([[url.prefix]]/basics/flow/#frame_tick), or without calling `show()` at all, setting `include_UI=True` will work as usual and take the screenshot immediately, including the UI. However, we cannot screenshot the UI while already in the midst of drawing the UI, as occurs inside the per-frame [`user_callback`]([[url.prefix]]/basics/interactive_UIs_and_animation/), and attempting to do so raises an error. Instead, pass `after_frame_finishes=True` to take the screenshot once the current frame is done.

```python
def callback():
    if psim.Button("Save with UI"):
        ps.screenshot("with_ui.png", transparent_bg=False, include_UI=True, after_frame_finishes=True)
```

Keep in mind: a delayed screenshot shows the scene and UI as they are after the frame finishes, not at the moment of the call. For instance, a structure removed later in the callback will not appear, and mid-frame ImGui UI changes will appear as they are at the end of the frame.

!!! warning "Capturing the UI runs your callback again"

    To capture screenshots with `include_UI=True`, Polyscope must rebuild the UI, and invoke your [callback]([[url.prefix]]/basics/interactive_UIs_and_animation/) again to do so, one or possibly multiple times. Anything your callback does on every run happens again, and the image shows the result. For instance, a callback which steps a simulation and saves every frame with `include_UI=True, after_frame_finishes=True` will actually advance two steps per saved image.

    To work around this, set up your program flow to use `frame_tick()` rather than `show()` (see [basic flow]([[url.prefix]]/basics/flow/#program-structure)), or ensure that the callback does not have any side effects. For instance, to step a simulation and save one image per step:

    ```python
    # initialize sim data
    # register structures to visualize it

    for step in range(100):
        # timestep sim, update positions and velocities, etc
        # update the visualized structures

        ps.frame_tick() # update the window and handle UI input

        # saves screenshot_000000.png, etc
        ps.screenshot(transparent_bg=False,
                      include_UI=True) # this part makes it tricky!
    ```


## Functions

???+ func "`#!python screenshot(filename=None, transparent_bg=True, include_UI=False, after_frame_finishes=False)`"

    Saves a screenshot to the path given as `filename`, with format inferred from the file extension. 

    The extension should be one of `.png`, or `.jpg`.
    
    If no name is given, screenshots are saved to the current directory, with file named like `screenshot_000000.png` numbered automatically in increasing order. The numbering is reset to `0` for each run of the program; existing files will be silently overwritten.

    If `transparent_bg` is `True`, the background will be rendered as transparent, and set as transparency alpha in the saved image if the file format supports it.

    If `include_UI` is true, the screenshot will be captured with the ImGui UI (panels, buttons, etc) visible (default: `False`). See [screenshots with the UI]([[url.prefix]]/features/screenshots/#screenshots-with-the-ui) for restrictions.

    If `after_frame_finishes` is true and a frame is being drawn, the screenshot is taken once that frame is finished, rather than immediately (default: `False`). The main value of this option is that it allows you to set `include_UI=True` no matter when `screenshot()` is called.


??? func "`#!python set_screenshot_extension(ext)`"
    
    ##### screenshot extension

    Set the extension used when taking automatically-numbered screenshots, either with `screenshot()` or by clicking the GUI button.

    The extension should be `.png`, or `.jpg`.

    ```python
    ps.set_screenshot_extension(".jpg")
    ps.screenshot() # saves screenshot_000000.jpg, etc
    ```


??? func "`#!python screenshot_to_buffer(transparent_bg=True, vertical_flip=True, include_UI=False)`"

    ##### screenshot to buffer

    Take a screenshot of the current view and return it as a numpy array of (h,w,4).

    See `screenshot()` for the meaning of most arguments.

    The openGL buffer layout is vertically-flipped from the usual image convention in Python. If `vertical_flip=True`, the buffer is flipped vertically before returning to match the usual convention.