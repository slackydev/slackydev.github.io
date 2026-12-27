# Windows

```api system/ui/window.xpr
Window ToolWindow Overlay
TWindow -Style -Native -Inside -TextAt -Paint -Input -MayClose -Open -Shut -AddTimer -Mark -Tick -NeedsPaint -PaintNow -Speak -PaintOn -Deliver -Kind
TTimer -Tick
Clipboard OnUnhandled ActiveWindow OpenWindows IsUIThread SyncUI PostUI LoopUntil UITime
```

## With controls

```api system/ui/widget.xpr
TWindow.Content TWindow.Find
```

```api system/ui/popup.xpr
TWindow.Menu TWindow.Shortcuts TWindow.Toast
```

```api system/ui/frame.xpr
TWindow.Framed
```

## For tests

`Render`, `Advance` and `Send` above belong to these.

```api system/ui/widget.xpr
TWindow.MouseTo TWindow.Press TWindow.Release TWindow.Wheel TWindow.Click TWindow.Key TWindow.TypeText
```

## Input

```api system/ui/base.xpr
TInputEvent EEvent EButton EWindowState TPoint TRect
```
