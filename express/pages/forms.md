# Your first window

`system/ui.xpr` makes windows with controls on Windows, Linux and macOS. It is part of Express, is written in Express, and needs nothing to be installed on Windows. On Linux it uses X11, cairo and Pango, which a desktop has.

```pascal shot=hello
import 'system/ui.xpr' as *

var win := Window('Hello', 420, 210)
var name := Input().Hint('Your name')
var answer := Text('')

win.Content(Column([
  Text('Who are you?').Style('title'),
  name,
  Row([Spacer(), Button('Say hello').Style('primary').OnClick(lambda()
    answer.Text := 'Hello ' + name.Text)]),
  answer
]))
win.Run()
```

![The window of the example](img/hello.png)

Three things to see here:

- **Controls are functions.** `Button('Save')` gives you a button. You don't place it at a position: `Row` and `Column` do that.
- **Settings are chained.** `.Style(..)`, `.Hint(..)` and `.OnClick(..)` each return the control, so they can follow each other.
- **What happens is a lambda**, or a method of your own with `addr(self.Save)`.

The larger examples that come with Express are good to read from, in this order: `examples/settings.xpr`, `window.xpr` (drawing by hand), `chat.xpr`, `paint.xpr`, and `simba.xpr`, which is an editor for scripts.

![The editor of examples/simba.xpr](img/simba.png)

## Open and close

| | |
|---|---|
| `win.Run()` | opens it, and waits until it is closed |
| `win.Start()` | opens it, and the script goes on beside it |
| `win.Wait()` | waits until it is closed, after `Start` |
| `win.Close()` | closes it |
| `win.AskToClose()` | the same as the X of the window: `OnClose` can refuse |
| `win.OnClose(f)` | `f` returns `False` to keep it open |

## The script goes on

The windows have a thread of their own. Your script can calculate in its main body, and the window still moves and answers:

```pascal
import 'system/ui.xpr' as *

var win := Window('Counting', 320, 120)
var text := Text('0')
win.Content(Column([text]))
win.Start()

for (var i := 0; (i < 50) and win.IsOpen; i += 1) do
  text.Text := i.ToStr()      // from the main body, without a lock
  Sleep(20)
win.Close()
```

There are three rules:

1. **What you give to `OnClick`, `Every` and so on runs in the thread of the windows.** They wait as long as it runs. Long work belongs in the main body, or in a [job](forms-work.html).
2. **Properties can be set from any thread**, as `text.Text` above.
3. **Adding and removing controls** goes into `win.Sync(..)` when it is done from another thread. Without it, you get an error that says so.

## Timers

```pascal
var clock := win.Every(1000, lambda()
  text.Text := FormatDateTime('hh:nn:ss', Now()))

win.After(5000, lambda()
  clock.Stop())
```

They end with the window.

## Good to know

- **Starting takes a moment**, because the toolkit is compiled together with your script. `main --unit-cache=<folder>` keeps it compiled, which about halves the time. An [executable](executables.html) starts at once.
- **You can import less.** `system/ui/controls.xpr` has the basic controls, and is compiled faster than all of `system/ui.xpr`. The [reference](api-forms.html) says which file has what.
- **An error in a handler** ends the script with its message. `OnUnhandled(f)` gets it instead.
- **Linux** uses X11. On a Wayland desktop it runs through XWayland.
- **macOS** is written, and has not run on a Mac yet.
- **Not there yet:** a caret that follows right-to-left text, input methods that show their text in the line, the pressure of a pen on Linux, and printing.
