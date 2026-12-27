# Arrays, records and enums

## Arrays

```pascal run
var a := [3, 1, 2]            // array of Int
var names: array of String    // empty

names += 'Ada'                // adds an item
names += ['Grace', 'Niklaus'] // or several
a.Sort()

print a, a.Len(), a.High(), a.Sum()
print names[0], names[1..3]   // the end is not included
print 'Ada' in names, names.IndexOf('Grace')
```

```output
[1, 2, 3] 3 2 6
Ada ['Grace', 'Niklaus']
True 1
```

Arrays count from 0. `SetLen` changes the length, and new items are zero. All methods are in [array methods](api-arrays.html).

**Arrays are shared.** After `b := a`, both names mean the same array:

```pascal run
var a := [1, 2, 3]
var b := a
var c := a.Copy()
b[0] := 99
print a, b, c
```

```output
[99, 2, 3] [99, 2, 3] [1, 2, 3]
```

A change of its length gives a variable an array of its own, if it shares one. If a function should not touch the caller's array, give it `a.Copy()`.

### Checking the index

**A wrong index is not checked unless you ask for it.** It then reads or writes other memory. Put this at the top while you write a script:

```pascal run
{$rangechecks on}
var a := [1, 2, 3]
try
  print a[5]
except on E: ERangeError do
  print E.Message
```

```output
Out of range: Index=5 for Array[0..2]
```

### More dimensions

```pascal run
var grid: array of array of Int
grid.SetLen(2, 3)
grid[1, 2] := 5
print grid, grid[1][2]
```

```output
[[0, 0, 0], [0, 0, 5]] 5
```

### Lists from an expression

```pascal run
print [for var i := 1 to 5 do i * i]
print [for var x in [1, 2, 3, 4] do where (x % 2 = 0) x * 10]
```

```output
[1, 4, 9, 16, 25]
[20, 40]
```

### Fixed size

`array[3] of Double` has its items in itself. It is copied when assigned, and needs no memory of its own, so it is the quicker one inside of records. The bounds can be anything, also an enum.

```pascal run
type TVector = array[3] of Double
var v: TVector := [1, 2, 3]
var w := v
w[0] := 9
print v[0], w[0]

var year: array[2024..2026] of Int
year[2025] := 7
print year[2025]
```

```output
1 9
7
```

## Records

A record is a value: assigning one copies it.

```pascal run
type
  TPoint = record
    x, y: Double

func TPoint.Length(): Double
  return Sqrt(self.x ** 2 + self.y ** 2)

var p: TPoint := [3, 4]
var q := p
q.x := 0
print p, q, p.Length()
```

```output
(3, 4) (0, 4) 5
```

On one line it is `record x, y: Int`. `packed record` leaves no room between fields, which some libraries want.

A field can be `private`, for the methods of the type only:

```pascal
type TAccount = record
  Owner: String
  private Balance: Int
```

### Taking a record apart

```pascal run
func GetSize(): (width, height: Int)
  return [640, 480]

var (w, h) := GetSize()
print w, h
```

```output
640 480
```

### `with`

```pascal run
type TPoint = record x, y: Int
var p: TPoint
with p do
  x := 1
  y := 2
print p
```

```output
(1, 2)
```

## Enums

```pascal run
type EColor = enum(Red, Green = 5, Blue)

var c := EColor.Green
print c, Ord(c), c.Next(), EColor(6)

for var each in EColor do print each
```

```output
Green 5 Blue Blue
Red
Green
Blue
```

Members are written with the name of the enum. With `{$scopedenums off}` in front of the declaration they are plain names, as in older Pascal.

## Sets

A set holds members of an enum, or characters and small numbers.

```pascal run
type EStyle = enum(Bold, Italic, Underline)

var s: set of EStyle := [EStyle.Bold]
s += EStyle.Italic
print s, EStyle.Bold in s, s.Len()
s -= EStyle.Bold
print s

var key := 'k_1'
if key[0] in ['a'..'z', '_'] then print 'a small letter'
```

```output
[Bold, Italic] True 2
[Italic]
a small letter
```

| | |
|---|---|
| `a + b`, `a - b`, `a * b` | in either, in `a` alone, in both |
| `a = b`, `a <= b` | the same, all of `a` is in `b` |
| `s.Include(x)`, `s.Exclude(x)` | the same as `+=` and `-=` |
| `s.Len()`, `s.ToArray()`, `for x in s` | |

## Pointers

```pascal run
var x: Int32 := 42
var p: ^Int32 := addr(x)
p^ := 100
print x

var a: array[3] of Int32 := [1, 2, 3]
p := addr(a[0])
print p[2]      // counts in items
Inc(p)          // the next item
print p^
```

```output
100
3
2
```

`p + n` and `p += n` count in bytes, unlike `Inc(p, n)` and `p[n]`.

`GetMem`, `AllocMem`, `FreeMem`, `Memmove` and `FillByte` work on memory directly. What you get from them you also have to free. A pointer does not keep alive what it points to.

## Your own names for types

```pascal
type TNames   = array of String
type TCompare = func(Int, Int): Int     // a function
type TAction  = lambda()                // a function that may use variables around it
type TSame    = typeof(x)               // the type of an expression
```

A `type` alone on its line opens a block with several.

## Methods for any type

A method can be added to every type, also to those that Express has itself:

```pascal run
func Int.IsEven(): Bool => self % 2 = 0
func String.Shout(): String => Uppercase(self) + '!'

print 4.IsEven(), 'hey'.Shout()
```

```output
True HEY!
```

[Properties](classes.html#properties) and [operators](functions.html#operators) work the same way.
