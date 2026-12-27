# The units of FPC

These units of Free Pascal and Lazarus are written again in Express. `uses` finds them, in Express and in [Pascal](pascal.html):

```pascal run
uses SysUtils, Classes, Math

print Trim('  a  '), Pos('l', 'hello'), Copy('hello', 2, 3)
print StringReplace('a-b-c', '-', '+', [rfReplaceAll]), 'a-b-c'.Split('-')
print Format('%d is %.1f %%', [3, 37.5])

var lines := new TStringList()
lines.CommaText := 'pear,apple'
lines.Sort()
print lines.Count, lines[0]
```

```output
a 3 llo
a+b+c ['a', 'b', 'c']
3 is 37.5 %
2 apple
```

Names, parameters and results are those of FPC, so its [reference](https://www.freepascal.org/docs-html/rtl/index.html) says what each one does. **`Pos` and `Copy` count from 1**, as in Pascal, while `s[0]` and the methods of a string count from 0.

| Unit | What is in it |
|---|---|
| `SysUtils` | strings, numbers, dates, files, folders, exceptions, and comparing strings with `<` |
| `Classes` | `TStringList`, `TList`, streams, components, `TThread` |
| `Contnrs` | object lists, stacks, queues, hash tables |
| `fgl` | generic lists and maps, `TFPGList<T>` and `TFPGMap<K, V>` |
| `Math` | more functions, and statistics |
| `StrUtils` | more for strings |
| `DateUtils` | calculating with dates |
| `Types` | points, sizes and rectangles |
| `Variants`, `TypInfo` | |
| `IniFiles` | settings in a text file |
| `FileUtil`, `LazFileUtils` | those of Lazarus |
| `SyncObjs` | locks and events as objects |
| `DynLibs`, `ctypes` | libraries |
| `Sockets`, `Serial` | networks and serial ports |
| `BaseUnix`, `Unix`, `SysCall` | on Linux |
| `Windows` | the part that programs without windows use |
| `cthreads` | empty. Express always has threads |

What a unit has is in the first part of its file, in [`system/rtl`](https://github.com/slackydev/Express/tree/main/system/rtl).
