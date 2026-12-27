# Drawing, images and charts

## Draw

Everything that paints gets a `TCanvas`. An image has one as well, and needs no window:

```pascal run
import 'system/ui.xpr' as *

var img := new TImage(200, 100)
img.Canvas.RoundRect(10, 10, 180, 80, 12, $4C8DFF)
img.Canvas.Text(30, 38, 'Hello', $FFFFFF, Font(18, 700))
img.Pixels[0, 0] := $FF0000
img.Save('hello.png')
print img.Width, img.Height
```

```output
200 100
```

For a window that is painted by hand, use `OnPaint`:

```pascal shot=drawing
import 'system/ui.xpr' as *

var win := Window('Drawing', 460, 220)
win.Background := $1E1F22
win.OnPaint(lambda(c: TCanvas)
  c.Shadow(20, 24, 160, 90, 10, 14, Fade($000000, 0.5))
  c.RoundRect(20, 20, 160, 90, 10, $4C8DFF)
  c.Text(40, 52, 'RoundRect', $FFFFFF, Font(16, 700))
  c.Circle(250, 65, 45, $E5A54B)
  c.Line(330, 110, 430, 20, $5BC98C, 6)
  for (var i := 0; i < 12; i += 1) do
    c.Rect(20 + i * 35, 140, 28, 50, Mix($4C8DFF, $C678DD, i / 11.0)))
win.Run()
```

![Shapes drawn on a canvas](img/drawing.png)

| | |
|---|---|
| `Rect`, `RoundRect`, `Circle`, `Line`, `Path` | shapes |
| `Text`, `Shadow` | |
| `Draw`, `DrawPart` | images |
| `Clip`, `Translate`, `Scale`, `Layer` | for what follows. `Layer` is for transparency |

Colours are written `$RRGGBB`. `Fade(color, 0.5)` makes one see-through.

`win.Repaint()` has the window painted again. `win.OnInput(f)` gets the mouse and the keyboard, see `examples/window.xpr`.

## Images

- `LoadImage(path)` and `ImageFrom(bytes)` read png, jpg, gif, bmp and what else the system can.
- `Picture('photo.jpg')` is a control that loads in the background, and `.Fit('contain')` says how it fills its place. GIF files move.
- `ImageFromRaw(data, w, h)` takes pixels from memory, for pictures that come from elsewhere. `img.Data` points to its pixels. Call `img.Touched(x, y, w, h)` after writing there.
- `Canvas(img)` shows an image to work on, with zoom. `OnDraw(f)` tells where the pen is, how hard it is pressed, and which button. `examples/paint.xpr` is a paint program made with it.

![examples/paint.xpr](img/paint.png)

`World()` is a surface without an end, for maps, or for nodes with lines between them. Controls are put on it with `world.Put(Button('A node'), 100, 50)`.

## Charts

```pascal shot=chart
import 'system/ui.xpr' as *

var win := Window('Charts', 700, 380)
win.Content(Column([
  Chart(['Mon', 'Tue', 'Wed', 'Thu']).Bars('Runs', [12.0, 19, 7, 14]).Bars('Errors', [2.0, 1, 4, 0]).Grow(),
  Chart().Line('Memory', [10.0, 12, 11, 15, 14, 18]).Keep(500).Limit('Most', 20).Grow()
]))
win.Run()
```

![Bars, and a line with a limit](img/chart.png)

There are `Line`, `Area`, `Bars` and `Dots`, and `.Stacked()` puts them on top of each other. `Push([..])` adds a point from any thread, and `Keep(500)` drops the oldest. The mouse shows the numbers, and the menu copies them.

## Rich text

```pascal shot=rich
import 'system/ui.xpr' as *

var win := Window('Rich text', 480, 200)
var text := RichText('**Bold**, *not bold*, `code` and [a link](https://example.org)
- one
- two
')
text.Write('Text can be ').Write('added', 'accent').Write(', and controls: ').Put(Button('a button'))
win.Content(Scroll(text))
win.Run()
```

![Text with several looks, a list and a button in it](img/rich.png)

It reads the common part of Markdown: bold, italic, struck, code, links, lists, quotes and headings. The text can be selected and copied. `examples/chat.xpr` is a chat made with it.

![examples/chat.xpr](img/chat.png)

Members: [canvas and images](api-forms-drawing.html), [charts and rich text](api-forms-charts.html).
