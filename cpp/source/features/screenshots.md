Polyscope includes simple functionality for saving screenshots from the current camera view to disk. The ImGui interface windows are hidden in screenshots by default, but [they can be included]([[url.prefix]]/features/screenshots/#screenshots-with-the-ui).

Screenshots can be taken manually by pressing the `[screenshot]` button in the options GUI window, or programmatically using the functions below. Clicking the GUI button generates a numbered screenshot file in the current directory; the arrow to the side of the button can be used to adjust the file format, transparency, and whether the UI is included.

It is **not** necessary to call `polyscope::show()` before taking screenshots. You can set up your scene and programmatically [configure the camera view]([[url.prefix]]/basics/camera_controls), then call `polyscope::screenshot()` to save a rendered image to disk, all without any user interaction.

**Example:** Register a mesh, position the camera, and take a screenshot
```cpp 
#include "polyscope/polyscope.h"
#include "polyscope/surface_mesh.h"

// Initialize Polyscope
polyscope::init();

// Register your mesh with Polyscope
polyscope::registerSurfaceMesh("input mesh", /* your verts */, /* your faces */);

// Position the camera
polyscope::view::lookAt(glm::vec3{10., 10., 0.}, glm::vec3{0., 2., 0.});

// Adjust some screenshot default settings if you'd like
polyscope::options::screenshotExtension = ".jpg";

// Take a screenshot
// It will be written to your current directory as screenshot_000000.jpg, etc
polyscope::screenshot();

// Set some options and save a named screenshot
polyscope::ScreenshotOptions opts;
opts.transparentBackground = false;
polyscope::screenshot("my_scene.jpg", opts);

// Get the pixels as a raw buffer
std::vector<unsigned char> img = polyscope::screenshotToBuffer(opts);
```

Options can be set using the `ScreenshotOptions` struct
```cpp
struct ScreenshotOptions {
  bool transparentBackground = true; // is the background transparent
  bool includeUI = false;            // are ImGui UI elements (panels, buttons, etc) visible
};
```

- If `transparentBackground` is `true`, the background will be rendered as transparent, and set as transparency alpha in the saved image if the file format supports it.
- If `includeUI` is `true`, the screenshot will be captured with the ImGui UI elements (panels, buttons, etc) visible. There are restrictions on when this can be used, see [screenshots with the UI]([[url.prefix]]/features/screenshots/#screenshots-with-the-ui) for details.

## Screenshots with the UI

The `includeUI` option can be used to include the ImGui panels in a screenshot. Because Polyscope uses ImGui's immediate-mode UI, capturing the UI is surprisingly complicated, and comes with some restrictions. In particular: it cannot be performed while the UI is already being built, and it requires invoking your callback additional times, which may have side effects. Both are explained in more detail below.

When `screenshot()` is called outside of a frame, such as between calls to [`frameTick()`]([[url.prefix]]/basics/flow/#frametick), or without calling `show()` at all, setting `includeUI=true` will work as usual and take the screenshot immediately, including the UI. However, we cannot screenshot the UI while already in the midst of drawing the UI, as occurs inside the per-frame [`userCallback`]([[url.prefix]]/basics/interactive_UIs_and_animation/), and attempting to do so raises an error. Instead, call `screenshotAfterFrameFinishes()` to take the screenshot once the current frame is done.

```cpp
void callback() {
  if (ImGui::Button("Save with UI")) {
    polyscope::ScreenshotOptions opts;
    opts.transparentBackground = false;
    opts.includeUI = true;
    polyscope::screenshotAfterFrameFinishes("with_ui.png", opts);
  }
}
```

Keep in mind: a delayed screenshot shows the scene and UI as they are after the frame finishes, not at the moment of the call. For instance, a structure removed later in the callback will not appear, and mid-frame ImGui UI changes will appear as they are at the end of the frame.

!!! warning "Capturing the UI runs your callback again"

    To capture screenshots with `includeUI = true`, Polyscope must rebuild the UI, and invoke your [callback]([[url.prefix]]/basics/interactive_UIs_and_animation/) again to do so, one or possibly multiple times. Anything your callback does on every run happens again, and the image shows the result. For instance, a callback which steps a simulation and saves every frame with `includeUI` using `screenshotAfterFrameFinishes()` will actually advance two steps per saved image.

    To work around this, set up your program flow to use `frameTick()` rather than `show()` (see [basic flow]([[url.prefix]]/basics/flow/#program-structure)), or ensure that the callback does not have any side effects. For instance, to step a simulation and save one image per step:

    ```cpp
    // initialize sim data
    // register structures to visualize it

    polyscope::ScreenshotOptions opts;
    opts.transparentBackground = false;
    opts.includeUI = true; // this part makes it tricky!

    for (int step = 0; step < 100; step++) {
      // timestep sim, update positions and velocities, etc
      // update the visualized structures

      polyscope::frameTick();      // update the window and handle UI input
      polyscope::screenshot(opts); // saves screenshot_000000.png, etc
    }
    ```


## Functions

???+ func "`#!cpp void screenshot(const ScreenshotOptions& options)`"
    
    ##### numbered screenshot

    Saves a screenshot to the current directory, with file named like `screenshot_000000.png`, numbered automatically in increasing order. The numbering is reset to `0` for each run of the program; existing files will be silently overwritten.

    See the options struct above for available options.

??? func "`#!cpp void screenshot(std::string filename, const ScreenshotOptions& options)`"
    
    ##### named screenshot

    Saves a screenshot to the path given as `filename`, with format inferred from the file extension. 

    The extension should be `.png`, or `.jpg`.
    
    See the options struct above for available options.

??? func "`#!cpp void screenshotAfterFrameFinishes(std::string filename, const ScreenshotOptions& options)`"
    
    ##### screenshot after frame finishes

    Like `screenshot()`, but if a frame is being drawn, the screenshot is taken once that frame is finished, rather than immediately. As with `screenshot()`, there is also a variant without a filename, which saves a numbered screenshot.

    The main value of this variant, as opposed to the simpler `screenshot()` is that this one allows you to set `includeUI=true` no matter when it is called.

    See the options struct above for available options.

??? func "`#!cpp std::vector<unsigned char> screenshotToBuffer(const ScreenshotOptions& options)`"
    
    ##### screenshot to buffer

    Take a screenshot from the current view and return it as a buffer. The dimensions are `view::bufferWidth` * `view::bufferHeight`, with entries RGBA at 1 byte each.
    
    See the options struct above for available options.

??? func "`#!cpp std::string options::screenshotExtension`"
    
    ##### screenshot extension

    Set the extension used when taking automatically-numbered screenshots, either with `screenshot()` or by clicking the GUI button.

    The extension should be `.png`, or `.jpg`.

    ```cpp
    polyscope::options::screenshotExtension = ".jpg";
    polyscope::screenshot(); // saves screenshot_000000.jpg, etc
    ```
