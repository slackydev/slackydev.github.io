# The basics

If you know Pascal, most of this is familiar. Blocks are made by indentation instead of `begin` and `end`, and a line needs no semicolon.

```pascal run
func Grade(points: Int): String
  if points >= 90 then
    return 'excellent'
  elif points >= 50 then
    return 'passed'
  else
    return 'try again'

for var p in [95, 60, 10] do
  print p, Grade(p)
```

```output
95 excellent
60 passed
10 try again
```

## Lines, blocks and comments

- A block is what is indented further than the line that opens it. Two spaces are usual.
- A block of one statement can stay on the same line: `if x > 0 then print x`.
- `;` puts several statements on one line. A `\` at the end of a line continues it on the next. Inside `( )` and `[ ]` lines continue by themselves.
- `pass` is a statement that does nothing.
- Names are not case-sensitive: `Print` and `print` are the same.

```pascal
// to the end of the line
{ over
  several lines }
(* the same, and they can be nested *)
```

## Variables

```pascal run
var a: Int               // a type. It starts as 0
var b := 5               // the type comes from the value
var c, d: Double = 1.5   // several
const LIMIT := 100

a := b + LIMIT
print a, b, c, d
```

```output
105 5 1.5 1.5
```

Every variable starts as zero, an empty string, an empty array or `nil`. `=` compares and `:=` assigns.

A variable lives in the block that declares it. A name declared in a loop or an `if` is not there after it.

> `const` says what you intend, but the compiler does not refuse an assignment to one yet.

## Types

| Type | Holds |
|---|---|
| `Int` | a whole number, as wide as an address: 64 bits in a 64-bit program |
| `Int8`, `Int16`, `Int32`, `Int64` | whole numbers of a fixed size |
| `UInt8`, `UInt16`, `UInt32`, `UInt64`, `UInt` | the same without a sign |
| `Double` (also `Float`), `Single` | numbers with a fraction, 64 and 32 bits |
| `Bool` | `True` or `False` |
| `Char` | one byte |
| `String` | bytes, normally UTF-8 |
| `UnicodeString` | UTF-16, for libraries that want it |
| `Pointer` | an address |

[Arrays, records, enums and sets](types.html) and [classes](classes.html) are on pages of their own.

Whole numbers convert to each other and to `Double` by themselves. The other way takes a function, `Trunc(x)` or `Round(x)`. A type's name converts too: `Int32(x)`, `Double(x)`.

```pascal run
print 1000000, 1 000 000   // spaces are allowed in a number
print $FF, 1.5e3, #65      // hexadecimal, with an exponent, a Char by its code
print Trunc(3.7), Round(3.7), Double(3) / 2
```

```output
1000000 1000000
255 1500 'A'
3 4 1.5
```

## Operators

From the weakest to the strongest:

| | |
|---|---|
| `:=` `+=` `-=` `*=` `/=` `%=` `&=` `\|=` `<<=` `>>=` | assign |
| `if(c) a else b` | choose a value |
| `or` | |
| `and` | both stop as soon as the answer is known |
| `as` | an object as another class |
| `=` `!=` `is` `is not` `in` `not in` | |
| `<` `>` `<=` `>=` | |
| `&` `\|` `xor` | on bits |
| `+` `-` | |
| `*` `/` `div` `%` `shl` `shr` `sar` | |
| `not` `-x` `~x` `@x` | |
| `**` | to the power of |

Two of them differ from Pascal and are worth remembering:

- **`/` between whole numbers gives a whole number**, as in C. Make one side a `Double` for a fraction.
- **`and` and `or` are weaker than comparisons**, so `a > 0 and b > 0` needs no parentheses.

```pascal run
print 7 / 2, 7 / 2.0, 7 % 2, 2 ** 10
print if(7 > 2) 'more' else 'less'

var x := 5
print x > 0 and x < 10, x in [1, 5, 9]
```

```output
3 3.5 1 1024
more
True True
```

There is no `++`. Use `x += 1` or `Inc(x)`.

## Strings

```pascal run
var s := 'Hello'
print s + ' world', "it's", s.Len()
print s[0], s[1..3], s[1..]      // counted from 0, the end is not included
print Uppercase(s), 5.ToStr() + '%', StrToInt('42') + 1

if 'H' = s[0] then print 'a capital H'
if s[0] in ['A'..'Z'] then print 'a capital'
```

```output
Hello world it's 5
'H' el ello
HELLO 5% 43
a capital H
a capital
```

- Both `'` and `"` work, and there are no escapes. A line break is `#10` or `Chr(10)`: `'one' + #10 + 'two'`. A string can also go over several lines.
- **Strings count from 0**, not from 1 as in Pascal.
- `Len()` counts bytes. A letter outside of ASCII, such as `ø`, is more than one.
- `+` joins strings. A number has to become one first, with `.ToStr()`.
- `=` and `!=` compare strings. `'x'` is a `String`, also when it is one letter, and `s[0]` is a `Char`. Write the string first when you compare the two, as above, or use `in`.
- For `'a' < 'b'` and `s[0] = 'x'`, put `uses SysUtils` at the top of the script. The [unit](api-rtl.html) brings the operators for them.

**Values in a string.** `$name` and `${expression}` are replaced by their `ToStr()`, and `$$` is a dollar sign:

```pascal run
var count := 3
print 'There are $count, and twice that is ${count * 2}'

var who := 'Ada'
print 'A string gets quotes: $who'
```

```output
There are 3, and twice that is 6
A string gets quotes: 'Ada'
```

For numbers that is what you want. To put a string into another one, use `+`, as `ToStr()` puts quotes around it.

**Strings are shared.** `b := a` does not copy, and writing to a character changes both. `Copy()` makes one of its own:

```pascal run
var a := 'cat'
var b := a
var c := a.Copy()
b[0] := 'h'
print a, b, c
```

```output
cat hat cat
```

More is in [built-in functions](api-builtin.html#strings-and-conversion), and all of FPC's `SysUtils` and `StrUtils` is [there as well](api-rtl.html).

## Printing

`print` writes its values with a space between them and ends the line. It takes everything: arrays, records and objects too.

```pascal run
print 'numbers:', [1, 2, 3], 2.5
print '%.2f'.Format(3.14159), '%5d|'.Format(42)
```

```output
numbers: [1, 2, 3] 2.5
3.14    42|
```

## Conditions

```pascal run
var n := 7
if n < 5 then
  print 'small'
elif n < 10 then
  print 'medium'
else
  print 'large'

switch n of
  case 1, 2: print 'one or two'
  case 5..9:
    print 'five to nine'
else
  print 'something else'
```

```output
medium
five to nine
```

`switch` works for numbers, characters, enums and strings. Only the matching case runs, so there is no `break` in it.

## Loops

```pascal run
for (var i := 0; i < 3; i += 1) do       // start; as long as; after each round
  print i

for var name in ['Ada', 'Niklaus'] do    // each item
  print name

var numbers := [1, 2, 3]
for ref x in numbers do                  // each item itself, so it can be changed
  x *= 10
print numbers

var n := 100
while n > 10 do n /= 2
print n

repeat
  n += 1
until n = 10
print n
```

```output
0
1
2
Ada
Niklaus
[10, 20, 30]
6
10
```

`break` leaves a loop, and `continue` goes on with the next round.

There is no `for i := 1 to 10`. For a list of numbers there is `[1..10]`:

```pascal run
for var i in [1..3] do print i
```

```output
1
2
3
```
