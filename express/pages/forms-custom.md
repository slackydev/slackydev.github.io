# Windows and controls of your own

## Other kinds of windows

```pascal
// a title bar of your own
var win := Window('Main', 500, 300)
win.Framed(TitleBar('Main', [Input().Hint('Search').Css('width: 200')]), Text('My own frame'))

// one that stays above its owner
var tools := ToolWindow('Tools', 160, 240, win)

// no frame, on top of everything, and one can see through it
var box := Overlay(220, 60).PlaceAt(100, 100)
box.ClicksPass()                       // the mouse goes through it, too
box.Content(Text('Score: 12').Css('color: white; back: #000000A0; radius: 8; pad: 10'))
```

| | |
|---|---|
| `win.State := EWindowState.FullScreen` | also `Maximized`, `Minimized`, `Normal` |
| `win.Hide()`, `win.Show()` | |
| `win.MoveTo(x, y)`, `win.Resize(w, h)` | |
| `win.Desk` | the screen that it is on, without the bars of the desktop |
| `win.OnTop()`, `win.FixedSize()` | before it is opened |

## A control of your own

Write a class that overrides what it needs:

```pascal shot=dot
import 'system/ui.xpr' as *

type
  TDot = class(TWidget)
    var Level: Double

    @override
    func Measure(maxWidth: Double): TPoint       // how large it wants to be
      return [40.0, 40.0]

    @override
    func Paint(c: TCanvas)                       // 0, 0 is its top left corner
      c.Circle(20, 20, 8 + 12 * self.Level, self.Color('accent'))

    @override
    func Input(e: TInputEvent)                   // e.Pos is seen from its corner
      if e.Kind = EEvent.MouseDown then
        self.Animate(200, lambda(part: Double)   // from 0 to 1
          self.Level := part
          self.Repaint())
        e.Handled := True

var big := new TDot()
big.Level := 1

var win := Window('Dot', 200, 90)
win.Content(Row([new TDot(), big]))
win.Run()
```

![Two dots, a small and a large one](img/dot.png)

- **In a theme** it is `dot`, the name of the class. Background, border, padding and shadow come from there.
- **`Repaint`** when it looks different, and **`Relayout`** when it has another size.
- **`Arrange`** gives the controls inside of it their places, with `kid.Place(x, y, w, h)`.
- **`self.Every(ms, f)`** is a timer that ends with the control.

**Screen readers** read the controls of the toolkit by themselves. Yours is read when it has a `Role` and a `Title`, or overrides `Describe`:

```pascal
    @override
    func Describe(s: TSpoken)
      s.Role := 'button'
      s.Name := 'Dot'
```

## Test without a screen

A window can be painted into an image, and the mouse, the keyboard and the clock can be made up. This needs no display, so it also works on a server:

```pascal run
import 'system/ui.xpr' as *

var win := Window('Test', 300, 200)
var pressed := 0
var button := Button('Go').OnClick(lambda()
  pressed += 1)
var field := Input()
win.Content(Column([button, field]))

win.Render(1)
win.Click(button)
win.Click(field)
win.TypeText('abc')
win.Key('Backspace')
win.Advance(500)                      // half a second goes by
print pressed, field.Text
win.Render(2).Save('test.png')        // as on a screen with 200%
```

```output
1 ab
```

The pictures on these pages were made that way.

Members: [windows](api-forms-window.html), and [what every control has](api-forms-widget.html).
