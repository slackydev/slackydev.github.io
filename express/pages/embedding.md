# Embed Express

A program written in Free Pascal or Lazarus runs scripts with one class, `TExpress`, from the unit `xpr.Express`.

## Add it to your project

1. In *Project > Project Inspector*, add the package **LazUtils**. Every Lazarus has it.
2. In *Project > Project Options > Paths*, with `Express` standing for the folder that you cloned:

| Setting | Folders |
|---|---|
| Other unit files | `Express/compiler`, and in it `backends/vm`, `backends/x64`, `imports`, `ffi`, `extra` |
| Include files | `Express/compiler`, and in it `backends/vm`, `backends/vm/includes`, `imports` |
| Libraries, on Windows | `Express/compiler/ffi/bin/win64`, or `win32` |

3. Ship the folder `Express/system` with your program. It is the part of the language that is written in Express.
4. On Unix, name `cthreads` first in the `uses` of your program, or threads of scripts will not work.

## Run a script

```delphi
program demo;
{$mode objfpc}{$H+}

uses
  {$ifdef UNIX}cthreads,{$endif}
  SysUtils, xpr.Types, xpr.Express;

var
  Script: TExpress;
begin
  Script := TExpress.Create;
  try
    // the folder that has `system` in it
    Script.Context.LibrarySearchPaths.Add(ExtractFilePath(ParamStr(0)));
    Script.RunCode('print ''Hello from a script''');
  finally
    Script.Free;
  end;
end.
```

`RunCode` and `RunFile` compile and run at once. Take the steps apart when you run something more than once, or want to know which part failed:

```delphi
Script.CompileFile('script.xpr');   // or Script.Compile(Source)
Script.Run();
Script.Run();
```

Pascal source runs too. Files named `.pas` are taken as Pascal, and for text there is a parameter: `Script.RunCode(Source, 'main.pas', xlPascal)`.

## Share variables

```delphi
var
  Lives: Int32 = 3;
...
Script.Bind
  .AddVar('Lives', @Lives, Script.GetType(xtInt32))   // the variable itself
  .AddVar('Player', 'Ada');                           // a copy of a value

Script.RunCode('Lives -= 1');
WriteLn(Lives);                                       // 2
```

The first form shares memory: whatever the script writes is in your variable at once. **The type has to be the one your variable has.** `Int32` in Pascal is `xtInt32`, and `string` is `xtAnsiString`.

Once the script has run, `GetVar` reads any of its global variables, as a Variant:

```delphi
Script.RunCode('var answer := 42');
WriteLn(Integer(Script.GetVar('answer')));
```

This works for numbers, characters, strings and `Bool`. For an array, a record or an object you get only its address, and it belongs to the script: it is gone once the script is freed or compiled anew.

## Give scripts a function

A native function gets the addresses of its arguments, and the address for its result:

```delphi
procedure _Add(const Params: PParamArray; const Result: Pointer); cdecl;
begin
  PInt64(Result)^ := PInt64(Params^[0])^ + PInt64(Params^[1])^;
end;

...
Script.Bind.AddFunction('Add', @_Add,
  [Script.GetType(xtInt64), Script.GetType(xtInt64)],   // parameters
   Script.GetType(xtInt64));                            // result, nil for none

Script.RunCode('print Add(2, 3)');
```

`Int` in a script is 64 bits wide in a 64-bit program, and 32 bits in a 32-bit one. `xtInt` is the type that follows it.

Parameters are passed as copies. For one that the native may change, give a last argument to `AddFunction` with `pbRef` in its place: `[pbRef, pbCopy]`.

## Call a function of the script

```delphi
var
  X: Int64 = 6;
  Y: Int64 = 7;
  Answer: Int64 = 0;
...
Script.RunCode('func Mul(x, y: Int): Int => x * y');
if Script.Call('Mul', [@Answer, @X, @Y]) then
  WriteLn(Answer);                                      // 42
```

The address of the result comes first, then those of the arguments. A function without a result starts with the arguments. `Call` needs a script that has run. If you only want to call its functions, `SetupVM` after `Compile` is enough.

From another thread, or while the script itself is running, use a `TExpressRunner`, which has a stack of its own.

## Output and errors

Without these, both go to the console. In a program with windows there is none, so set them:

```delphi
Script.OnOutput       := @Form1.ScriptOutput;
Script.OnRuntimeError := @Form1.ScriptError;
...
procedure TForm1.ScriptOutput(const Text: string; NewLine: Boolean);
procedure TForm1.ScriptError(const Msg: string; const DocPos: TDocPos; const Trace: string);
```

A mistake in the source is another matter. `Compile` raises it, as an `ExpressError` from the unit `xpr.Errors`. Its message has the line and a mark under the place:

```delphi
try
  Script.Compile(Source);
except
  on E: ExpressError do
    Memo1.Text := E.Message;
end;
```

```text
__main__:1:7: error: Identifier `foo` is not defined
  1 | print foo
    |       ^~~
```

`E.DocPos` has the line and column as numbers. An error while the script *runs* does not raise in your program: `OnRuntimeError` gets it, and `Run` returns.

## Stop, pause, resume

Run the script in a thread of its own, and call these from yours:

| | |
|---|---|
| `Script.Stop()` | ends it. `Run` returns, and no error is reported. `finally` blocks do not run |
| `Script.Pause()` | holds it, until `Script.Resume()`. `Script.Call` works meanwhile |
| `Script.IsPaused()` | |

A script notices at the next round of a loop. It does not notice inside a native function that takes long, or in a loop under `{$jit max}` that calls nothing. `Stop` also ends a `Sleep` and the `Wait` of a [`TSignal`](threads.html#wait-for-another-thread).

## Start faster

Set `Script.UnitCacheDir` to a folder, and imported units are kept there compiled. They are compiled again when their source changes. This is worth most for scripts with windows, because the toolkit is written in Express. You can delete the folder at any time.

## Windows of scripts on macOS

macOS allows windows only on the main thread. A program without a message loop of its own starts its script with `RunBesideMainThread`, from `xpr.MainThread`. One that has a loop sets `OnMainThread`, a procedure that runs a job on the main thread.

## Programs written for Lape

`xpr.Lape` has `TExpressCompiler`, with the calls that a host such as [Simba](https://github.com/Villavu/Simba) makes to [Lape](https://github.com/nielsAD/lape). Your natives stay as they are:

```delphi
uses xpr.Lape;

procedure _Add(const Params: PParamArray; const Result: Pointer); cdecl;
begin
  PInt32(Result)^ := PInt32(Params^[0])^ + PInt32(Params^[1])^;
end;

...
Compiler := TExpressCompiler.Create('begin WriteLn(Add(2, 3)); end.');
Compiler.addGlobalFunc('function Add(a, b: Int32): Int32', @_Add);
Compiler.OnWrite := @Form1.ScriptOutput;
if Compiler.Compile() then
  Compiler.Run();
```

| In Lape | Here |
|---|---|
| `TLapeCompiler` | `TExpressCompiler` |
| `lpException` | `xpException` |
| `ltInt32`, `ltString` .. | `xtInt32`, `xtAnsiString` .. |
| `TLapeCodeRunner` | `TExpressCodeRunner` |

Scripts run in [`{$mode lape}`](pascal.html#lape), where strings count from 1. An `object` type of the host becomes a class, made with `new TImage(..)` or `TImage.Create(..)`. For a complete small host, read `tests/runtests/testlape.pas` in the Express repository.
