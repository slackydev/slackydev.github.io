# The editor

`Editor` is a control for source code, with line numbers, folding, several carets, completion and undo.

```pascal shot=editor
import 'system/ui.xpr' as *

var ed := Editor('func Digits(n: Int): Int
  while n > 0 do
    n /= 10
    Result += 1

print Digits(12345)
var digit := 7')
ed.Language(ExpressLanguage()).Gutter('numbers folds signs').CompleteWords()

var win := Window('Editor', 640, 240)
win.Content(Column([ed.Grow()]))

ed.Mark('error-mark', 1, 2, 7, 'What is wrong with it')   // line, from, to
ed.MarkLine('running', 3)
win.Run()
```

![An editor with a marked line and an underlined word](img/editor.png)

Lines and columns count from 0.

| | |
|---|---|
| `ed.Text` | all of it |
| `ed.Gutter('numbers folds signs')` | what the margin shows |
| `ed.Mark(..)`, `ed.MarkLine(..)` | marks a part, or a line, with a name of the theme |
| `ed.ShowHits('digit')` | shows where this is |
| `ed.OnGutter(f)` | a click into the margin, as for breakpoints |
| `ed.Zoom := 2`, `OnZoom(f)` | larger text. Ctrl with the wheel does it too |
| `ed.Locked()` | for reading only |

Alt and a click sets another caret, and Ctrl+D the next one at the same word.

## Languages

`ExpressLanguage()` and `PascalLanguage()` are there, and `LanguageOf(path)` picks one by the extension. For another one, fill in a `TLanguage` with its words, comments and quotes. That gives you highlighting, Ctrl+/ for comments, and indenting.

For full control, write a highlighter. It gets a line, and the state that the line before it ended in. It puts names on parts of the line, and returns the state for the next one, such as 1 for "inside a comment":

```pascal
func Shout(line: String; state: Int; spans: TSpans): Int
  for (var i := 0; i < line.Len(); i += 1) do
    if line[i] in ['A'..'Z'] then spans.Add(i, i + 1, 'keyword')
  return state

ed.Highlighter(Shout)
```

It is called again only for lines that changed. The names are in the theme: `.keyword { color: accent; bold: true; }`.

## Completion

`CompleteWords()` offers the words of the text. `OnComplete(f)` offers what your program knows. It gets the line up to the caret:

```pascal
ed.OnComplete(lambda(line: String): array of TSuggestion
  return [Suggest('Print', 'code', 'writes a line'), Suggest('Pause')])
```

## The same text twice

The text itself is `ed.Document`, and two editors can show the same one: `second.Document := first.Document`.

Members: [the editor](api-forms-editor.html).
