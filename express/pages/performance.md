# Make it fast

Express has an interpreter, and a JIT compiler that turns functions into machine code while the script runs. **Your code is interpreted unless you ask for the JIT.** One line at the top is usually all it takes:

```pascal run
{$jit max}
{$rangechecks off}

func CountPrimes(limit: Int): Int
  for (var n := 2; n < limit; n += 1) do
    var prime := True
    for (var d := 2; d * d <= n; d += 1) do
      if n % d = 0 then
        prime := False
        break
    if prime then Result += 1

print CountPrimes(100000)
```

```output
9592
```

With 300000 instead of 100000, this took 225 ms without the first line and 39 ms with it, on the machine where this page was checked.

| Setting | |
|---|---|
| `max` | the full compiler, for x86-64. The fastest |
| `low` | joins the machine code of single instructions, on 32 and 64-bit x86 |
| `off` | the interpreter |
| `auto` | the default: your code is interpreted |

`{$jit max}` holds for what follows it in the file. `@jit('max')` is for the one function below it.

An [executable](executables.html) is always native code, and needs none of this.

## What helps

- **Set the length of an array first** when you know it. This makes the largest difference of all: filling an array of three million numbers took 54 ms with `SetLen` and `a[i] := x`, and 3.9 seconds with `a += x`.
- **Pass large records with `ref`**, so that they are not copied.
- **Small functions that are called very often** can be put in place of their calls. Write `@inline` above the function, and `{$inline on}` in front of the code that calls it. Both are needed.
- **Leave range checks off** where the speed matters and the code is tested.

`MarkTime()` gives milliseconds with a fraction:

```pascal
var start := MarkTime()
Work()
print MarkTime() - start, 'ms'
```

## If something behaves differently

The compiled code should do exactly what the interpreter does. If a script goes wrong, run it once with `{$jit off}`. If that helps, you have found a bug in the JIT, and a short script that shows it is very welcome as an [issue](https://github.com/slackydev/Express/issues).

One difference is intended: a host can't [stop or pause](embedding.html#stop-pause-resume) a script inside a loop under `{$jit max}` that calls nothing.

## Directives

They stand on a line of their own, and hold for what follows in the file.

| | Default | |
|---|---|---|
| `{$jit max}` | auto | see above |
| `{$rangechecks on}`, `{$r+}` | off | checks every index |
| `{$assertions on}`, `{$c+}` | off | compiles `Assert` |
| `{$inline on}` | off | calls to `@inline` functions may be replaced by their code |
| `{$hints off}`, `{$warnings off}` | on | what the compiler remarks |
| `{$scopedenums off}` | on | `Red` instead of `EColor.Red` |
| `{$zerobasedstrings off}` | on | strings count from 1 |
| `{$callbacks off}` | on | `cdecl` on a function is only read |
| `{$ifdef NAME}` `{$ifndef NAME}` `{$else}` `{$endif}` | | [leaves code out](units.html#different-code-for-different-systems) |
