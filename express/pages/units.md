# Files and units

## Import a file

Any file can be imported. Its names are then behind the alias:

```pascal file=geometry.xpr
// geometry.xpr
const UNIT_CIRCLE := 1.0

func Area(r: Double): Double
  return PI * r * r
```

```pascal run
import 'geometry.xpr' as G
print '%.2f'.Format(G::Area(2))
```

```output
12.57
```

`as *` makes them your own, without an alias:

```pascal run
import 'geometry.xpr' as *
print '%.2f'.Format(Area(1))
```

```output
3.14
```

The path is seen from the file that imports, then from the folders of `-u`. An imported file sees what it imports itself, and never the names of the one that imports it.

The files of `system/` come with Express, and are always found:

```pascal run
import 'system/collections.xpr' as *
var seen := new TSet<String>()
seen.Add('one')
print seen.Contains('one'), seen.Contains('two')
```

```output
True False
```

Generic classes, such as this one, need `as *`.

## Units

A file that starts with `unit` can keep things to itself. What is in `interface` is public, and what is in `implementation` is not:

```pascal file=shapes.xpr
unit Shapes

interface
func Area(r: Double): Double      // only the header

implementation
var calls: Int                    // nobody else sees this

func Area(r: Double): Double
  ref calls
  calls += 1
  return PI * r * r

initialization
print 'Shapes is ready'

finalization
print 'Shapes was used ' + calls.ToStr() + ' times'
```

```pascal run
import 'shapes.xpr' as S
print '%.2f'.Format(S::Area(2))
```

```output
Shapes is ready
12.57
Shapes was used 1 times
```

`initialization` runs where the unit is first imported. `finalization` runs when the program ends, also after an error. Each part can be left out. A unit that several files import is compiled and started once.

## `uses`

`uses` finds units by name, as in Pascal, with the extension `.xpr`, `.pas` or `.pp`. That is how to get at FPC's own units, of which Express has [many](api-rtl.html):

```pascal run
uses SysUtils, StrUtils
print Trim('  spaces  ') + '|', ReverseString('abc')
```

```output
spaces| cba
```

Names can be written with or without the unit: `Trim(s)` or `SysUtils.Trim(s)`. Pascal and Express units can use each other.

## When a name is taken

Everything that Express has is also in the namespace `system`. If your script has something of the same name, that still reaches the original:

```pascal run
func Max(a, b: Int): Int
  print 'my own'
  return system::Max(a, b)

print Max(3, 5)
```

```output
my own
5
```

## Different code for different systems

```pascal run
{$ifdef WINDOWS}
const SLASH := '\'
{$else}
const SLASH := '/'
{$endif}
print 'folder' + SLASH + 'file'
```

```output
folder/file
```

The names are those of FPC: `WINDOWS`, `LINUX`, `DARWIN`, `UNIX`, `CPU64` and so on. `EXECUTABLE` is defined in an [executable](executables.html), and `main -d<name>` adds one of your own. `{$ifndef}` is the opposite of `{$ifdef}`.

## Units without their source

`main --export=<dir> mylib.xpr` writes `mylib.xpu`, one file with the unit and all that it imports. It is imported by its old name, `import 'mylib.xpr' as L`, or with `uses mylib`, and taken when the source is not there.

- It works with **the same version of Express, on the same kind of system**. Anything else is an error that says so.
- In a [host](embedding.html), it needs one that adds the same names.
- Generic functions and types are in it in a readable form. The rest is compiled.
- A unit that imports an exported one can't be exported itself.
