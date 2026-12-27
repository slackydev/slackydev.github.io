# Classes

```pascal run
type TAnimal = class
  var Name: String
  var Legs: Int = 4

  constructor Create(name: String)
    self.Name := name

  @virtual
  func Speak(): String => 'something'

  func Introduce()
    print self.Name + ' says ' + self.Speak()

type TBird = class(TAnimal)
  @override
  constructor Create(name: String)
    inherited(name)
    self.Legs := 2

  @override
  func Speak(): String => 'Tweet, not ' + inherited()

var pet: TAnimal := new TBird('Tweety')
pet.Introduce()
print pet.Legs, pet
```

```output
Tweety says Tweet, not something
2 TAnimal[Name: 'Tweety', Legs: 2]
```

- `new TBird(..)` makes an object. A class without a parent descends from `TObject`.
- Fields of the object are always written with `self.` in front.
- `inherited(..)` calls the same method of the parent class, with the arguments that you give it.
- A constructor with the same parameters as that of the parent needs `@override`, as here.
- A method that descendants may replace is `@virtual`, and the one that replaces it is `@override`. `@abstract` is one without a body worth calling.

## How long an object lives

Objects are counted. One is freed when the last variable that refers to it is gone, so there is nothing to free by hand. A class can declare `Free`, which runs at that moment:

```pascal run
type TFile = class
  func Free()
    print 'closed'

func Work()
  var f := new TFile()
  print 'working'

Work()
print 'done'
```

```output
working
closed
done
```

`x.Free()` on a variable gives up only the reference that `x` holds, and sets it to `nil`. Others keep the object alive.

Objects that refer to each other in a circle are found and freed too. Their `Free` does not run.

## Which class is it?

```pascal run
type TShape = class
type TCircle = class(TShape)
  var Radius: Double

var s: TShape := new TCircle()
print s is TCircle, s.ClassName(), s.InheritsFrom(TShape)

if s is TCircle then
  (s as TCircle).Radius := 2

var none: TShape
print none = nil, s != nil
```

```output
True TCircle True
True True
```

`as` raises an `EInvalidCast` when the object is of another class. `class of TShape` is the type of a variable that holds a class.

A class that is used before it can be written out is announced with an empty `type TOther = class`.

## Private and protected

```pascal
type TAccount = class
  var Owner: String                // public
  private var balance: Int         // for the methods of this class
  protected var limit: Int         // and for those of its descendants
```

The word stands in front of each field that it is for. It applies to fields, not to methods yet.

## Properties

A property looks like a field and runs code. One that returns something is for reading, and one that takes a value is for writing:

```pascal run
type TBox = class
  var FWidth: Int

  property Width(): Int
    return self.FWidth

  property Width(value: Int)
    if value < 0 then value := 0
    self.FWidth := value

var box := new TBox()
box.Width := -5
print box.Width
box.Width := 30
print box.Width
```

```output
0
30
```

A property with an index is read as `x.Items[i]`. The one named `__index__` is that of the object itself, and with a method `High` it works in `for` as well:

```pascal run
type TWeek = class
  var FDays: array of String

  constructor Create()
    self.FDays := ['Mon', 'Tue', 'Wed']

  property __index__(i: Int): String
    return self.FDays[i]

  property __index__(i: Int; name: String)
    self.FDays[i] := name

  func High(): Int => self.FDays.High()

var week := new TWeek()
week[1] := 'Tuesday'
for var day in week do print day
```

```output
Mon
Tuesday
Wed
```

## Static functions

They belong to the class, and have no object:

```pascal run
type TPoint = class
  var X, Y: Int

@static
func TPoint.Make(x, y: Int): TPoint
  Result := new TPoint()
  Result.X := x
  Result.Y := y

print TPoint.Make(3, 4).Y
```

```output
4
```

Declare them outside of the class, as here.

## Adding to a class

As to any type, methods can be added to a class from anywhere: `func TAnimal.Rename(s: String)`. They can't be `@virtual`.

## Generic classes

See [generics](functions.html#generics).
