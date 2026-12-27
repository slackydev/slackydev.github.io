# Errors

```pascal run
type EMyError = class(Exception)

func Check(age: Int)
  if age < 0 then raise EMyError('An age below zero')
  print 'fine'

try
  Check(20)
  Check(-1)
except on E: EMyError do
  print 'Mine: ' + E.Message
except on E: Exception do
  print E.ClassName() + ': ' + E.Message
```

```output
fine
Mine: An age below zero
```

The first `except on` that fits takes the error. An `except` alone takes all of them. `raise` by itself, in a handler, passes the error on.

`finally` runs in any case, also after a `return`. It has a `try` of its own:

```pascal run
func Work()
  try
    print 'working'
    raise Exception('it broke')
  finally
    print 'cleaning up'

try
  Work()
except on E: Exception do
  print E.Message
```

```output
working
cleaning up
it broke
```

## Errors of the runtime

| Class | When |
|---|---|
| `EDivByZero` | a whole number is divided by zero |
| `ERangeError` | an index is outside of its array or string, [if that is checked](types.html#checking-the-index) |
| `EAccessViolation` | `nil`, or a wrong address, is used |
| `EInvalidCast` | `as` with an object of another class |
| `EStackOverflow` | a function calls itself without end |
| `EIntOverflow`, `EConvertError`, `EOutOfMemory`, `EAbstractError` | as they say |
| `EAssertion` | an `Assert` that does not hold |

All but `ERangeError` and `EAssertion` are an `ENativeError`, and every one is an `Exception`.

```pascal run
var zero := 0
try
  print 10 div zero
except on E: EDivByZero do
  print E.Message
```

```output
Division by zero
```

## An error that nobody handles

ends the script. You see the message, the place, and how the script got there:

```pascal run
func Half(n: Int): Int
  if n % 2 != 0 then raise Exception('not even')
  return n / 2

print Half(4)
print Half(5)
```

```output
2
=== Fatal RuntimeError ====================
not even
from Half (example.xpr:2:22) [pc=954]
  at (example.xpr:6:7) [pc=42]

=== Stacktrace ============================
Stack Trace:
  at   (example.xpr:6:1) [pc=55]
  from (example.xpr:6:1) [pc=264]
```

`main -q` ends with exit code 0 all the same. Only a mistake in the source gives 1.

## Assertions

`Assert` checks what you take for granted. It is only compiled with the directive:

```pascal run
{$assertions on}
var list := [1, 2]
try
  Assert(list.Len() = 3, 'three items')
except on E: EAssertion do
  print E.Message
```

```output
Assertion failure: 'three items'
```

## Mistakes in the source

The compiler stops at the first one, and marks it:

```pascal run fails
var names := ['Ada', 'Grace']
print names.Lenght()
```

```output
example.xpr:2:13: error: `array of String` has no method `Lenght`
  2 | print names.Lenght()
    |             ^~~~~~
```

Hints and warnings do not stop it. `{$hints off}` and `{$warnings off}` silence them.
