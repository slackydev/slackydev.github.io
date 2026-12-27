# Functions

```pascal run
func Add(a, b: Int): Int
  return a + b

func Twice(x: Int): Int => x * 2      // the short form, for one expression

func Hello()                          // without a result
  print 'Hello'

print Add(2, 3), Twice(4)
Hello()
```

```output
5 8
Hello
```

The result can also be assigned to `Result`, which can be read and changed until the function ends. That suits functions that build something up:

```pascal run
func Evens(limit: Int): array of Int
  for (var i := 0; i < limit; i += 2) do
    Result += i

print Evens(10)
```

```output
[0, 2, 4, 6, 8]
```

## Parameters

```pascal run
func Greet(name: String; greeting: String = 'Hello'; times: Int = 1)
  for var i in [1..2] do
    if i <= times then print greeting + ', ' + name

Greet('Ada')
Greet('Grace', 'Hi')
Greet('Niklaus', times := 2)     // by name, the others keep their default
```

```output
Hello, Ada
Hi, Grace
Hello, Niklaus
Hello, Niklaus
```

`;` stands between groups of parameters, and `,` between names of the same type.

**`ref`** passes the variable itself, so that the function can change it:

```pascal run
func Swap(ref a, b: Int)
  var t := a
  a := b
  b := t

var x := 1
var y := 2
Swap(x, y)
print x, y
```

```output
2 1
```

Records and fixed-size arrays are copied otherwise. For a large one, `ref` is also the quicker way.

## Several with one name

Functions can share a name if their parameters differ. The best match is called.

```pascal run
func Describe(x: Int): String => 'a number'
func Describe(x: String): String => 'a text'
print Describe(1), Describe('one')
```

```output
a number a text
```

## Global variables

A function can read and change the variables of the script. Say so with `ref` if it changes one:

```pascal run
var total := 0

func Count(n: Int)
  ref total
  total += n

Count(2)
Count(3)
print total
```

```output
5
```

It works without `ref` too, and the compiler gives a hint. The hint is there because a misspelt or shared name is easily changed by accident.

## Lambdas

A lambda is a function without a name, to be given to another one or stored.

```pascal run
type TChange = lambda(Int): Int

func Apply(list: array of Int; f: TChange): array of Int
  for var x in list do Result += f(x)

print Apply([1, 2, 3], lambda(x: Int): Int => x * x)

print Apply([1, 2, 3], lambda(x: Int): Int
  var y := x * 10
  return y + 1)
```

```output
[1, 4, 9]
[11, 21, 31]
```

It may use the variables around it. It shares them, and keeps them for as long as it lives, so it can be returned, stored or given to a thread:

```pascal run
type TCounter = lambda(): Int

func Counter(): TCounter
  var n := 0
  return lambda(): Int
    n += 1
    return n

var first := Counter()
var other := Counter()
print first(), first(), other()
```

```output
1 2 1
```

Each call of `Counter` has its own `n`, and each round of a loop has its own variables. There are two exceptions, which must not be used after the function is over: a `ref` parameter, and `self` in a method of a record.

An ordinary function can be given where a lambda is wanted. For a method of an object, write `addr(self.Save)`.

## Functions in functions

```pascal run
func Outer(): Int
  var sum := 0
  func AddTo(n: Int)
    sum += n
  AddTo(1)
  AddTo(2)
  return sum

print Outer()
```

```output
3
```

## Generics

`<T>` stands for a type that is filled in when the function is used:

```pascal run
func Largest<T: numeric>(list: array of T): T
  Result := list[0]
  for var x in list do
    if x > Result then Result := x

print Largest([3, 9, 2]), Largest([1.5, 0.5])
print Largest<Double>([1.0, 2.5])     // said outright
```

```output
9 1.5
2.5
```

`: numeric`, `: array` and `: pointer` limit what `T` may be. A method can be generic for all arrays:

```pascal run
func array.Second<T>(): T => self[1]
print ['a', 'b', 'c'].Second()
```

```output
b
```

Generic types are made into real ones with `specialize`, and `new` can do it on the spot. See also [collections](api-collections.html).

```pascal run
type TPair<A, B> = class
  var Left: A
  var Right: B
  constructor Create(l: A; r: B)
    self.Left  := l
    self.Right := r

type TEntry = specialize TPair<String, Int>

var e: TEntry := new TEntry('age', 36)
var p := new TPair<Int, Int>(1, 2)
print e.Left, e.Right, p.Right
```

```output
age 36 2
```

## Operators

```pascal run
type TPoint = record
  x, y: Int

operator + (a, b: TPoint): TPoint
  return [a.x + b.x, a.y + b.y]

operator = (a, b: TPoint): Bool => (a.x = b.x) and (a.y = b.y)

var p: TPoint := [1, 2]
var q: TPoint := [10, 20]
print p + q, p = q
```

```output
(11, 22) False
```

`operator :=` says how another type is assigned to yours. Its first parameter is a `ref` to the target:

```pascal run
type TCelsius = record Degrees: Double

operator := (ref c: TCelsius; x: Double)
  c.Degrees := x

var t: TCelsius
t := 21.5
print t.Degrees
```

```output
21.5
```

With `@autocast` on the line above it, it is also used where such a value is given to a function.

## Annotations

A line that starts with `@` says something about the function below it.

| | |
|---|---|
| `@virtual`, `@override`, `@abstract`, `@static` | for [methods](classes.html) |
| `@inline` | may be put [in place of its calls](performance.html#what-helps) |
| `@jit('max')` | how it is [compiled](performance.html): `max`, `low`, `off` |
| `@opt('jit:max; rangechecks:off')` | several settings at once |
| `@native('library::name')` | the function is in a [library](ffi.html) |
| `@waits` | with `@native`: it may sleep for long |
| `@autocast` | for `operator :=` |
