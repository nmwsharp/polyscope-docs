# ImPlot API Reference

All functions are in the `polyscope.implot` namespace. Please see the [ImPlot project](https://www.github.com/epezent/implot) for full documentation of ImPlot functions and features.

These Python bindings are a 1:1 mapping of the C++ ImPlot API, with concessions only for syntax that is not possible in Python. For example, C++ functions that take pointers and modify their arguments in-place instead return a Python tuple of `(is_changed, new_value)`.

See [here for an example UI]([[url.prefix]]/basics/interactive_UIs_and_animation/#sample-custom-ui).

## Functions

```python
BeginPlot(
    title_id: str,
    size: tuple[float, float] = (-1.0, 0.0),
    flags: int = 0,
    ) -> bool
EndPlot() -> None
BeginSubplots(
    title_id: str,
    rows: int,
    cols: int,
    size: tuple[float, float] = (-1.0, 0.0),
    flags: int = 0,
    row_ratios: Sequence[float] = [],
    col_ratios: Sequence[float] = [],
    ) -> bool
EndSubplots() -> None
SetupAxis(
    axis: int,
    label: str = '',
    flags: int = 0,
    ) -> None
SetupAxisLimits(
    axis: int,
    vmin: float,
    vmax: float,
    cond: int = 2,
    ) -> None
SetupAxisFormat(
    axis: int,
    fmt: str,
    ) -> None
SetupAxisTicks(
    axis: int,
    values: NDArray[numpy.float64],
    labels: Sequence[str] = [],
    keep_default: bool = False,
    ) -> None
SetupAxisTicks(
    axis: int,
    v_min: float,
    v_max: float,
    n_ticks: int,
    labels: Sequence[str] = [],
    keep_default: bool = False,
    ) -> None
SetupAxisScale(
    axis: int,
    scale: int,
    ) -> None
SetupAxisLimitsConstraints(
    axis: int,
    v_min: float,
    v_max: float,
    ) -> None
SetupAxisZoomConstraints(
    axis: int,
    z_min: float,
    z_max: float,
    ) -> None
SetupAxes(
    x_label: str,
    y_label: str,
    x_flags: int = 0,
    y_flags: int = 0,
    ) -> None
SetupAxesLimits(
    x_min: float,
    x_max: float,
    y_min: float,
    y_max: float,
    cond: int = 2,
    ) -> None
SetupLegend(
    location: int,
    flags: int = 0,
    ) -> None
SetupMouseText(
    location: int,
    flags: int = 0,
    ) -> None
SetupFinish() -> None
PlotLine(
    label_id: str,
    values: NDArray[numpy.float64],
    xscale: float = 1.0,
    xstart: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotLine(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotScatter(
    label_id: str,
    values: NDArray[numpy.float64],
    xscale: float = 1.0,
    xstart: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotScatter(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotBubbles(
    label_id: str,
    values: NDArray[numpy.float64],
    szs: NDArray[numpy.float64],
    xscale: float = 1.0,
    xstart: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotBubbles(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    szs: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotPolygon(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotStairs(
    label_id: str,
    values: NDArray[numpy.float64],
    xscale: float = 1.0,
    xstart: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotStairs(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotShaded(
    label_id: str,
    values: NDArray[numpy.float64],
    yref: float = 0.0,
    xscale: float = 1.0,
    xstart: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotShaded(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    yref: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotShaded(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys1: NDArray[numpy.float64],
    ys2: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotBars(
    label_id: str,
    values: NDArray[numpy.float64],
    bar_size: float = 0.67,
    shift: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotBars(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    bar_size: float,
    spec: ImPlotSpec = ...,
    ) -> None
PlotBarGroups(
    label_ids: Sequence[str],
    values: NDArray[numpy.float64],
    group_size: float = 0.67,
    shift: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotErrorBars(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    err: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotErrorBars(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    neg: NDArray[numpy.float64],
    pos: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotStems(
    label_id: str,
    values: NDArray[numpy.float64],
    ref: float = 0.0,
    scale: float = 1.0,
    start: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotStems(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    ref: float = 0.0,
    spec: ImPlotSpec = ...,
    ) -> None
PlotInfLines(
    label_id: str,
    values: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotPieChart(
    label_ids: Sequence[str],
    values: NDArray[numpy.float64],
    x: float,
    y: float,
    radius: float,
    label_fmt: str = '%.1f',
    angle0: float = 90,
    spec: ImPlotSpec = ...,
    ) -> None
PlotHeatmap(
    label_id: str,
    values: NDArray[numpy.float64],
    scale_min: float = 0.0,
    scale_max: float = 0.0,
    label_fmt: str = '%.1f',
    bounds_min: tuple[float, float] = (0.0, 0.0),
    bounds_max: tuple[float, float] = (1.0, 1.0),
    spec: ImPlotSpec = ...,
    ) -> None
PlotHistogram(
    label_id: str,
    values: NDArray[numpy.float64],
    bins: int = -2,
    bar_scale: float = 1.0,
    range: tuple[float, float] = (0.0, 0.0),
    spec: ImPlotSpec = ...,
    ) -> float
PlotHistogram2D(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    x_bins: int = -2,
    y_bins: int = -2,
    range: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0),
    spec: ImPlotSpec = ...,
    ) -> float
PlotDigital(
    label_id: str,
    xs: NDArray[numpy.float64],
    ys: NDArray[numpy.float64],
    spec: ImPlotSpec = ...,
    ) -> None
PlotImage(
    label_id: str,
    tex_ref: int,
    bounds_min: tuple[float, float],
    bounds_max: tuple[float, float],
    uv0: tuple[float, float] = (0.0, 0.0),
    uv1: tuple[float, float] = (1.0, 1.0),
    tint_col: tuple[float, float, float, float] = (1.0, 1.0, 1.0, 1.0),
    spec: ImPlotSpec = ...,
    ) -> None
PlotText(
    text: str,
    x: float,
    y: float,
    pix_offset: tuple[float, float] = (0.0, 0.0),
    spec: ImPlotSpec = ...,
    ) -> None
PlotDummy(
    label_id: str,
    spec: ImPlotSpec = ...,
    ) -> None
DragPoint(
    id: int,
    x: float,
    y: float,
    col: tuple[float, float, float, float],
    size: float = 4.0,
    flags: int = 0,
    ) -> tuple[bool, float, float]
DragLineX(
    id: int,
    x: float,
    col: tuple[float, float, float, float],
    thickness: float = 1.0,
    flags: int = 0,
    ) -> tuple[bool, float]
DragLineY(
    id: int,
    y: float,
    col: tuple[float, float, float, float],
    thickness: float = 1.0,
    flags: int = 0,
    ) -> tuple[bool, float]
DragRect(
    id: int,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    col: tuple[float, float, float, float],
    flags: int = 0,
    ) -> tuple[bool, float, float, float, float]
Annotation(
    x: float,
    y: float,
    col: tuple[float, float, float, float],
    pix_offset: tuple[float, float],
    clamp: bool,
    round: bool = False,
    ) -> None
Annotation(
    x: float,
    y: float,
    col: tuple[float, float, float, float],
    pix_offset: tuple[float, float],
    clamp: bool,
    text: str,
    ) -> None
TagX(
    x: float,
    col: tuple[float, float, float, float],
    round: bool = False,
    ) -> None
TagX(
    x: float,
    col: tuple[float, float, float, float],
    text: str,
    ) -> None
TagY(
    y: float,
    col: tuple[float, float, float, float],
    round: bool = False,
    ) -> None
TagY(
    y: float,
    col: tuple[float, float, float, float],
    text: str,
    ) -> None
SetAxis(axis: int) -> None
SetAxes(
    x_axis: int,
    y_axis: int,
    ) -> None
PixelsToPlot(
    pix: tuple[float, float],
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float]
PixelsToPlot(
    x: float,
    y: float,
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float]
PlotToPixels(
    plt: tuple[float, float],
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float]
PlotToPixels(
    x: float,
    y: float,
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float]
GetPlotPos() -> tuple[float, float]
GetPlotSize() -> tuple[float, float]
GetPlotMousePos(
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float]
GetPlotLimits(
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float, float, float]
IsPlotHovered() -> bool
IsAxisHovered(axis: int) -> bool
IsSubplotsHovered() -> bool
IsPlotSelected() -> bool
GetPlotSelection(
    x_axis: int = -1,
    y_axis: int = -1,
    ) -> tuple[float, float, float, float]
CancelPlotSelection() -> None
HideNextItem(
    hidden: bool = True,
    cond: int = 2,
    ) -> None
IsItemHidden(label_id: str) -> bool
BeginAlignedPlots(
    group_id: str,
    vertical: bool = True,
    ) -> bool
EndAlignedPlots() -> None
BeginLegendPopup(
    label_id: str,
    mouse_button: int = 1,
    ) -> bool
EndLegendPopup() -> None
IsLegendEntryHovered(label_id: str) -> bool
BeginDragDropTargetPlot() -> bool
BeginDragDropTargetAxis(axis: int) -> bool
BeginDragDropTargetLegend() -> bool
EndDragDropTarget() -> None
BeginDragDropSourcePlot(flags: int = 0) -> bool
BeginDragDropSourceAxis(
    axis: int,
    flags: int = 0,
    ) -> bool
BeginDragDropSourceItem(
    label_id: str,
    flags: int = 0,
    ) -> bool
EndDragDropSource() -> None
GetStyle() -> ImPlotStyle
StyleColorsAuto(dst: ImPlotStyle | None = None) -> None
StyleColorsClassic(dst: ImPlotStyle | None = None) -> None
StyleColorsDark(dst: ImPlotStyle | None = None) -> None
StyleColorsLight(dst: ImPlotStyle | None = None) -> None
PushStyleColor(
    idx: int,
    col: int,
    ) -> None
PushStyleColor(
    idx: int,
    col: tuple[float, float, float, float],
    ) -> None
PopStyleColor(count: int = 1) -> None
PushStyleVar(
    idx: int,
    val: float,
    ) -> None
PushStyleVar(
    idx: int,
    val: int,
    ) -> None
PushStyleVar(
    idx: int,
    val: tuple[float, float],
    ) -> None
PopStyleVar(count: int = 1) -> None
GetLastItemColor() -> tuple[float, float, float, float]
IsLastItemHidden() -> bool
GetStyleColorName(idx: int) -> str
GetMarkerName(idx: int) -> str
NextMarker() -> int
AddColormap(
    name: str,
    cols: Sequence[tuple[float, float, float, float]],
    qual: bool = True,
    ) -> int
GetColormapCount() -> int
GetColormapName(cmap: int) -> str
GetColormapIndex(name: str) -> int
PushColormap(cmap: int) -> None
PushColormap(name: str) -> None
PopColormap(count: int = 1) -> None
NextColormapColor() -> tuple[float, float, float, float]
GetColormapSize(cmap: int = -1) -> int
GetColormapColor(
    idx: int,
    cmap: int = -1,
    ) -> tuple[float, float, float, float]
SampleColormap(
    t: float,
    cmap: int = -1,
    ) -> tuple[float, float, float, float]
ColormapScale(
    label: str,
    scale_min: float,
    scale_max: float,
    size: tuple[float, float] = (0.0, 0.0),
    format: str = '%g',
    flags: int = 0,
    cmap: int = -1,
    ) -> None
ColormapSlider(
    label: str,
    t: float,
    format: str = '',
    cmap: int = -1,
    ) -> tuple[bool, float, tuple[float, float, float, float]]
ColormapButton(
    label: str,
    size: tuple[float, float] = (0.0, 0.0),
    cmap: int = -1,
    ) -> bool
BustColorCache(plot_title_id: str | None = None) -> None
GetInputMap() -> ImPlotInputMap
MapInputDefault(dst: ImPlotInputMap | None = None) -> None
MapInputReverse(dst: ImPlotInputMap | None = None) -> None
ItemIcon(col: tuple[float, float, float, float]) -> None
ItemIcon(col: int) -> None
ColormapIcon(cmap: int) -> None
GetPlotDrawList() -> polyscope_bindings.imgui.ImDrawList
PushPlotClipRect(expand: float = 0.0) -> None
PopPlotClipRect() -> None
ShowStyleSelector(label: str) -> bool
ShowColormapSelector(label: str) -> bool
ShowInputMapSelector(label: str) -> bool
ShowStyleEditor(ref: ImPlotStyle | None = None) -> None
ShowUserGuide() -> None
ShowMetricsWindow(p_open: bool = True) -> bool
```

## Classes

### ImPlotSpec

**Properties:**

```python
LineColor: tuple[float, float, float, float]
LineWeight: float
FillColor: tuple[float, float, float, float]
FillAlpha: float
Marker: int
MarkerSize: float
MarkerLineColor: tuple[float, float, float, float]
MarkerFillColor: tuple[float, float, float, float]
Size: float
Offset: int
Stride: int
Flags: int
```

**Methods:**

```python
__init__() -> None
__init__(
    *,
    LineColor: tuple[float, float, float, float] = (0.0, 0.0, 0.0, -1.0),
    LineWeight: float = 1.0,
    FillColor: tuple[float, float, float, float] = (0.0, 0.0, 0.0, -1.0),
    FillAlpha: float = 1.0,
    Marker: int = -2,
    MarkerSize: float = 4.0,
    MarkerLineColor: tuple[float, float, float, float] = (0.0, 0.0, 0.0, -1.0),
    MarkerFillColor: tuple[float, float, float, float] = (0.0, 0.0, 0.0, -1.0),
    Size: float = 4.0,
    Offset: int = 0,
    Stride: int = -1,
    Flags: int = 0,
    ) -> None
```

### ImPlotStyle

**Properties:**

```python
PlotDefaultSize: tuple[float, float]
PlotMinSize: tuple[float, float]
PlotBorderSize: float
MinorAlpha: float
MajorTickLen: tuple[float, float]
MinorTickLen: tuple[float, float]
MajorTickSize: tuple[float, float]
MinorTickSize: tuple[float, float]
MajorGridSize: tuple[float, float]
MinorGridSize: tuple[float, float]
PlotPadding: tuple[float, float]
LabelPadding: tuple[float, float]
LegendPadding: tuple[float, float]
LegendInnerPadding: tuple[float, float]
LegendSpacing: tuple[float, float]
MousePosPadding: tuple[float, float]
AnnotationPadding: tuple[float, float]
FitPadding: tuple[float, float]
DigitalPadding: float
DigitalSpacing: float
Colormap: int
UseLocalTime: bool
UseISO8601: bool
Use24HourClock: bool
```

**Methods:**

```python
GetColor(idx: int) -> tuple[float, float, float, float]
SetColor(
    idx: int,
    color: tuple[float, float, float, float],
    ) -> None
GetColorCount() -> int
```

### ImPlotInputMap

**Properties:**

```python
Pan: int
PanMod: int
Fit: int
Select: int
SelectCancel: int
SelectMod: int
SelectHorzMod: int
SelectVertMod: int
Menu: int
OverrideMod: int
ZoomMod: int
ZoomRate: float
```

## Constants

```python
IMPLOT_AUTO: int = -1
IMPLOT_AUTO_COL: tuple = (0.0, 0.0, 0.0, -1.0)
ImAxis_X1: ImAxis_ = 0
ImAxis_X2: ImAxis_ = 1
ImAxis_X3: ImAxis_ = 2
ImAxis_Y1: ImAxis_ = 3
ImAxis_Y2: ImAxis_ = 4
ImAxis_Y3: ImAxis_ = 5
ImAxis_COUNT: ImAxis_ = 6
ImPlotProp_LineColor: ImPlotProp_ = 0
ImPlotProp_LineColors: ImPlotProp_ = 1
ImPlotProp_LineWeight: ImPlotProp_ = 2
ImPlotProp_FillColor: ImPlotProp_ = 3
ImPlotProp_FillColors: ImPlotProp_ = 4
ImPlotProp_FillAlpha: ImPlotProp_ = 5
ImPlotProp_Marker: ImPlotProp_ = 6
ImPlotProp_MarkerSize: ImPlotProp_ = 7
ImPlotProp_MarkerSizes: ImPlotProp_ = 8
ImPlotProp_MarkerLineColor: ImPlotProp_ = 9
ImPlotProp_MarkerLineColors: ImPlotProp_ = 10
ImPlotProp_MarkerFillColor: ImPlotProp_ = 11
ImPlotProp_MarkerFillColors: ImPlotProp_ = 12
ImPlotProp_Size: ImPlotProp_ = 13
ImPlotProp_Offset: ImPlotProp_ = 14
ImPlotProp_Stride: ImPlotProp_ = 15
ImPlotProp_Flags: ImPlotProp_ = 16
ImPlotFlags_None: ImPlotFlags_ = 0
ImPlotFlags_NoTitle: ImPlotFlags_ = 1
ImPlotFlags_NoLegend: ImPlotFlags_ = 2
ImPlotFlags_NoMouseText: ImPlotFlags_ = 4
ImPlotFlags_NoInputs: ImPlotFlags_ = 8
ImPlotFlags_NoMenus: ImPlotFlags_ = 16
ImPlotFlags_NoBoxSelect: ImPlotFlags_ = 32
ImPlotFlags_NoFrame: ImPlotFlags_ = 64
ImPlotFlags_Equal: ImPlotFlags_ = 128
ImPlotFlags_Crosshairs: ImPlotFlags_ = 256
ImPlotFlags_CanvasOnly: ImPlotFlags_ = 55
ImPlotAxisFlags_None: ImPlotAxisFlags_ = 0
ImPlotAxisFlags_NoLabel: ImPlotAxisFlags_ = 1
ImPlotAxisFlags_NoGridLines: ImPlotAxisFlags_ = 2
ImPlotAxisFlags_NoTickMarks: ImPlotAxisFlags_ = 4
ImPlotAxisFlags_NoTickLabels: ImPlotAxisFlags_ = 8
ImPlotAxisFlags_NoInitialFit: ImPlotAxisFlags_ = 16
ImPlotAxisFlags_NoMenus: ImPlotAxisFlags_ = 32
ImPlotAxisFlags_NoSideSwitch: ImPlotAxisFlags_ = 64
ImPlotAxisFlags_NoHighlight: ImPlotAxisFlags_ = 128
ImPlotAxisFlags_Opposite: ImPlotAxisFlags_ = 256
ImPlotAxisFlags_Foreground: ImPlotAxisFlags_ = 512
ImPlotAxisFlags_Invert: ImPlotAxisFlags_ = 1024
ImPlotAxisFlags_AutoFit: ImPlotAxisFlags_ = 2048
ImPlotAxisFlags_RangeFit: ImPlotAxisFlags_ = 4096
ImPlotAxisFlags_PanStretch: ImPlotAxisFlags_ = 8192
ImPlotAxisFlags_LockMin: ImPlotAxisFlags_ = 16384
ImPlotAxisFlags_LockMax: ImPlotAxisFlags_ = 32768
ImPlotAxisFlags_TickLabelsInside: ImPlotAxisFlags_ = 65536
ImPlotAxisFlags_Lock: ImPlotAxisFlags_ = 49152
ImPlotAxisFlags_NoDecorations: ImPlotAxisFlags_ = 15
ImPlotAxisFlags_AuxDefault: ImPlotAxisFlags_ = 258
ImPlotSubplotFlags_None: ImPlotSubplotFlags_ = 0
ImPlotSubplotFlags_NoTitle: ImPlotSubplotFlags_ = 1
ImPlotSubplotFlags_NoLegend: ImPlotSubplotFlags_ = 2
ImPlotSubplotFlags_NoMenus: ImPlotSubplotFlags_ = 4
ImPlotSubplotFlags_NoResize: ImPlotSubplotFlags_ = 8
ImPlotSubplotFlags_NoAlign: ImPlotSubplotFlags_ = 16
ImPlotSubplotFlags_ShareItems: ImPlotSubplotFlags_ = 32
ImPlotSubplotFlags_LinkRows: ImPlotSubplotFlags_ = 64
ImPlotSubplotFlags_LinkCols: ImPlotSubplotFlags_ = 128
ImPlotSubplotFlags_LinkAllX: ImPlotSubplotFlags_ = 256
ImPlotSubplotFlags_LinkAllY: ImPlotSubplotFlags_ = 512
ImPlotSubplotFlags_ColMajor: ImPlotSubplotFlags_ = 1024
ImPlotLegendFlags_None: ImPlotLegendFlags_ = 0
ImPlotLegendFlags_NoButtons: ImPlotLegendFlags_ = 1
ImPlotLegendFlags_NoHighlightItem: ImPlotLegendFlags_ = 2
ImPlotLegendFlags_NoHighlightAxis: ImPlotLegendFlags_ = 4
ImPlotLegendFlags_NoMenus: ImPlotLegendFlags_ = 8
ImPlotLegendFlags_Outside: ImPlotLegendFlags_ = 16
ImPlotLegendFlags_Horizontal: ImPlotLegendFlags_ = 32
ImPlotLegendFlags_Sort: ImPlotLegendFlags_ = 64
ImPlotLegendFlags_Reverse: ImPlotLegendFlags_ = 128
ImPlotMouseTextFlags_None: ImPlotMouseTextFlags_ = 0
ImPlotMouseTextFlags_NoAuxAxes: ImPlotMouseTextFlags_ = 1
ImPlotMouseTextFlags_NoFormat: ImPlotMouseTextFlags_ = 2
ImPlotMouseTextFlags_ShowAlways: ImPlotMouseTextFlags_ = 4
ImPlotDragToolFlags_None: ImPlotDragToolFlags_ = 0
ImPlotDragToolFlags_NoCursors: ImPlotDragToolFlags_ = 1
ImPlotDragToolFlags_NoFit: ImPlotDragToolFlags_ = 2
ImPlotDragToolFlags_NoInputs: ImPlotDragToolFlags_ = 4
ImPlotDragToolFlags_Delayed: ImPlotDragToolFlags_ = 8
ImPlotDragToolFlags_NoMove: ImPlotDragToolFlags_ = 16
ImPlotDragToolFlags_NoResize: ImPlotDragToolFlags_ = 32
ImPlotColormapScaleFlags_None: ImPlotColormapScaleFlags_ = 0
ImPlotColormapScaleFlags_NoLabel: ImPlotColormapScaleFlags_ = 1
ImPlotColormapScaleFlags_Opposite: ImPlotColormapScaleFlags_ = 2
ImPlotColormapScaleFlags_Invert: ImPlotColormapScaleFlags_ = 4
ImPlotItemFlags_None: ImPlotItemFlags_ = 0
ImPlotItemFlags_NoLegend: ImPlotItemFlags_ = 1
ImPlotItemFlags_NoFit: ImPlotItemFlags_ = 2
ImPlotLineFlags_None: ImPlotLineFlags_ = 0
ImPlotLineFlags_Segments: ImPlotLineFlags_ = 1024
ImPlotLineFlags_Loop: ImPlotLineFlags_ = 2048
ImPlotLineFlags_SkipNaN: ImPlotLineFlags_ = 4096
ImPlotLineFlags_NoClip: ImPlotLineFlags_ = 8192
ImPlotLineFlags_Shaded: ImPlotLineFlags_ = 16384
ImPlotScatterFlags_None: ImPlotScatterFlags_ = 0
ImPlotScatterFlags_NoClip: ImPlotScatterFlags_ = 1024
ImPlotBubblesFlags_None: ImPlotBubblesFlags_ = 0
ImPlotPolygonFlags_None: ImPlotPolygonFlags_ = 0
ImPlotPolygonFlags_Concave: ImPlotPolygonFlags_ = 1024
ImPlotStairsFlags_None: ImPlotStairsFlags_ = 0
ImPlotStairsFlags_PreStep: ImPlotStairsFlags_ = 1024
ImPlotStairsFlags_Shaded: ImPlotStairsFlags_ = 2048
ImPlotShadedFlags_None: ImPlotShadedFlags_ = 0
ImPlotBarsFlags_None: ImPlotBarsFlags_ = 0
ImPlotBarsFlags_Horizontal: ImPlotBarsFlags_ = 1024
ImPlotBarGroupsFlags_None: ImPlotBarGroupsFlags_ = 0
ImPlotBarGroupsFlags_Horizontal: ImPlotBarGroupsFlags_ = 1024
ImPlotBarGroupsFlags_Stacked: ImPlotBarGroupsFlags_ = 2048
ImPlotErrorBarsFlags_None: ImPlotErrorBarsFlags_ = 0
ImPlotErrorBarsFlags_Horizontal: ImPlotErrorBarsFlags_ = 1024
ImPlotStemsFlags_None: ImPlotStemsFlags_ = 0
ImPlotStemsFlags_Horizontal: ImPlotStemsFlags_ = 1024
ImPlotInfLinesFlags_None: ImPlotInfLinesFlags_ = 0
ImPlotInfLinesFlags_Horizontal: ImPlotInfLinesFlags_ = 1024
ImPlotPieChartFlags_None: ImPlotPieChartFlags_ = 0
ImPlotPieChartFlags_Normalize: ImPlotPieChartFlags_ = 1024
ImPlotPieChartFlags_IgnoreHidden: ImPlotPieChartFlags_ = 2048
ImPlotPieChartFlags_Exploding: ImPlotPieChartFlags_ = 4096
ImPlotPieChartFlags_NoSliceBorder: ImPlotPieChartFlags_ = 8192
ImPlotHeatmapFlags_None: ImPlotHeatmapFlags_ = 0
ImPlotHeatmapFlags_ColMajor: ImPlotHeatmapFlags_ = 1024
ImPlotHistogramFlags_None: ImPlotHistogramFlags_ = 0
ImPlotHistogramFlags_Horizontal: ImPlotHistogramFlags_ = 1024
ImPlotHistogramFlags_Cumulative: ImPlotHistogramFlags_ = 2048
ImPlotHistogramFlags_Density: ImPlotHistogramFlags_ = 4096
ImPlotHistogramFlags_NoOutliers: ImPlotHistogramFlags_ = 8192
ImPlotHistogramFlags_ColMajor: ImPlotHistogramFlags_ = 16384
ImPlotDigitalFlags_None: ImPlotDigitalFlags_ = 0
ImPlotImageFlags_None: ImPlotImageFlags_ = 0
ImPlotTextFlags_None: ImPlotTextFlags_ = 0
ImPlotTextFlags_Vertical: ImPlotTextFlags_ = 1024
ImPlotDummyFlags_None: ImPlotDummyFlags_ = 0
ImPlotCond_None: ImPlotCond_ = 0
ImPlotCond_Always: ImPlotCond_ = 1
ImPlotCond_Once: ImPlotCond_ = 2
ImPlotCol_FrameBg: ImPlotCol_ = 0
ImPlotCol_PlotBg: ImPlotCol_ = 1
ImPlotCol_PlotBorder: ImPlotCol_ = 2
ImPlotCol_LegendBg: ImPlotCol_ = 3
ImPlotCol_LegendBorder: ImPlotCol_ = 4
ImPlotCol_LegendText: ImPlotCol_ = 5
ImPlotCol_TitleText: ImPlotCol_ = 6
ImPlotCol_InlayText: ImPlotCol_ = 7
ImPlotCol_AxisText: ImPlotCol_ = 8
ImPlotCol_AxisGrid: ImPlotCol_ = 9
ImPlotCol_AxisTick: ImPlotCol_ = 10
ImPlotCol_AxisBg: ImPlotCol_ = 11
ImPlotCol_AxisBgHovered: ImPlotCol_ = 12
ImPlotCol_AxisBgActive: ImPlotCol_ = 13
ImPlotCol_Selection: ImPlotCol_ = 14
ImPlotCol_Crosshairs: ImPlotCol_ = 15
ImPlotCol_COUNT: ImPlotCol_ = 16
ImPlotStyleVar_PlotDefaultSize: ImPlotStyleVar_ = 0
ImPlotStyleVar_PlotMinSize: ImPlotStyleVar_ = 1
ImPlotStyleVar_PlotBorderSize: ImPlotStyleVar_ = 2
ImPlotStyleVar_MinorAlpha: ImPlotStyleVar_ = 3
ImPlotStyleVar_MajorTickLen: ImPlotStyleVar_ = 4
ImPlotStyleVar_MinorTickLen: ImPlotStyleVar_ = 5
ImPlotStyleVar_MajorTickSize: ImPlotStyleVar_ = 6
ImPlotStyleVar_MinorTickSize: ImPlotStyleVar_ = 7
ImPlotStyleVar_MajorGridSize: ImPlotStyleVar_ = 8
ImPlotStyleVar_MinorGridSize: ImPlotStyleVar_ = 9
ImPlotStyleVar_PlotPadding: ImPlotStyleVar_ = 10
ImPlotStyleVar_LabelPadding: ImPlotStyleVar_ = 11
ImPlotStyleVar_LegendPadding: ImPlotStyleVar_ = 12
ImPlotStyleVar_LegendInnerPadding: ImPlotStyleVar_ = 13
ImPlotStyleVar_LegendSpacing: ImPlotStyleVar_ = 14
ImPlotStyleVar_MousePosPadding: ImPlotStyleVar_ = 15
ImPlotStyleVar_AnnotationPadding: ImPlotStyleVar_ = 16
ImPlotStyleVar_FitPadding: ImPlotStyleVar_ = 17
ImPlotStyleVar_DigitalPadding: ImPlotStyleVar_ = 18
ImPlotStyleVar_DigitalSpacing: ImPlotStyleVar_ = 19
ImPlotStyleVar_COUNT: ImPlotStyleVar_ = 20
ImPlotScale_Linear: ImPlotScale_ = 0
ImPlotScale_Time: ImPlotScale_ = 1
ImPlotScale_Log10: ImPlotScale_ = 2
ImPlotScale_SymLog: ImPlotScale_ = 3
ImPlotMarker_None: ImPlotMarker_ = -2
ImPlotMarker_Auto: ImPlotMarker_ = -1
ImPlotMarker_Circle: ImPlotMarker_ = 0
ImPlotMarker_Square: ImPlotMarker_ = 1
ImPlotMarker_Diamond: ImPlotMarker_ = 2
ImPlotMarker_Up: ImPlotMarker_ = 3
ImPlotMarker_Down: ImPlotMarker_ = 4
ImPlotMarker_Left: ImPlotMarker_ = 5
ImPlotMarker_Right: ImPlotMarker_ = 6
ImPlotMarker_Cross: ImPlotMarker_ = 7
ImPlotMarker_Plus: ImPlotMarker_ = 8
ImPlotMarker_Asterisk: ImPlotMarker_ = 9
ImPlotMarker_Vertical: ImPlotMarker_ = 10
ImPlotMarker_Horizontal: ImPlotMarker_ = 11
ImPlotMarker_COUNT: ImPlotMarker_ = 12
ImPlotColormap_Deep: ImPlotColormap_ = 0
ImPlotColormap_Dark: ImPlotColormap_ = 1
ImPlotColormap_Pastel: ImPlotColormap_ = 2
ImPlotColormap_Paired: ImPlotColormap_ = 3
ImPlotColormap_Viridis: ImPlotColormap_ = 4
ImPlotColormap_Plasma: ImPlotColormap_ = 5
ImPlotColormap_Hot: ImPlotColormap_ = 6
ImPlotColormap_Cool: ImPlotColormap_ = 7
ImPlotColormap_Pink: ImPlotColormap_ = 8
ImPlotColormap_Jet: ImPlotColormap_ = 9
ImPlotColormap_Twilight: ImPlotColormap_ = 10
ImPlotColormap_RdBu: ImPlotColormap_ = 11
ImPlotColormap_BrBG: ImPlotColormap_ = 12
ImPlotColormap_PiYG: ImPlotColormap_ = 13
ImPlotColormap_Spectral: ImPlotColormap_ = 14
ImPlotColormap_Greys: ImPlotColormap_ = 15
ImPlotLocation_Center: ImPlotLocation_ = 0
ImPlotLocation_North: ImPlotLocation_ = 1
ImPlotLocation_South: ImPlotLocation_ = 2
ImPlotLocation_West: ImPlotLocation_ = 4
ImPlotLocation_East: ImPlotLocation_ = 8
ImPlotLocation_NorthWest: ImPlotLocation_ = 5
ImPlotLocation_NorthEast: ImPlotLocation_ = 9
ImPlotLocation_SouthWest: ImPlotLocation_ = 6
ImPlotLocation_SouthEast: ImPlotLocation_ = 10
ImPlotBin_Sqrt: ImPlotBin_ = -1
ImPlotBin_Sturges: ImPlotBin_ = -2
ImPlotBin_Rice: ImPlotBin_ = -3
ImPlotBin_Scott: ImPlotBin_ = -4
```
