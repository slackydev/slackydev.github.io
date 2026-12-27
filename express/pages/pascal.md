# Pascal source

Express also compiles Object Pascal. A file with the extension `.pas` or `.pp` is read as Pascal:

```pascal file=hello.pas
program Hello;

{$mode objfpc}{$H+}

uses SysUtils, Classes;

var
  List: TStringList;
  i: Integer;
begin
  List := TStringList.Create;
  try
    List.Add('pear');
    List.Add('apple');
    List.Sort;
    for i := 0 to List.Count - 1 do
      WriteLn(Format('%d: %s', [i, List[i]]));
  finally
    List.Free;
  end;
end.
```

```bash
main64 -q hello.pas
```

```text
0: apple
1: pear
```

It handles units, classes, interfaces, generics, variants, `array of const` and most of FPC's syntax. It is still called experimental, so expect to meet something that is missing.

`-dFPC` defines `FPC`, which sources written for it often ask for.

## The units of FPC

These are there, written in Express, and Express scripts can use them too: `SysUtils`, `Classes`, `StrUtils`, `Math`, `DateUtils`, `Types`, `Contnrs`, `fgl`, `IniFiles`, `Variants`, `TypInfo`, `SyncObjs`, `Sockets`, `Serial`, `DynLibs`, `ctypes`, `BaseUnix`, `Unix`, `Windows`, `FileUtil` and `LazFileUtils`. [What each is for](api-rtl.html).

A unit of your own is found beside the program, or in a folder given with `-u`. FPC's compiled `.ppu` files can't be used, only source.

## What is different from FPC

- **Strings count from 0**, unless the file says `{$zerobasedstrings off}` or uses the Lape mode.
- Strings are not copied when they are written to, see [strings](language.html#strings).
- Objects are counted. `Free` works as you expect, and an object that you forget to free goes by itself.
- `Read` and `ReadLn` are not there yet.
- A class has no table of its published properties, so they can't be reached by name.

## Lape

`{$mode lape}` reads scripts written for [Lape](https://github.com/nielsAD/lape), the language of Simba. Strings count from 1, `operator +=` can be declared, `raise 'text'` works, and a `var` parameter needs no type. The containers `TMap`, `TStringMap`, `THeap` and `TArrayBuffer` are [there](api-containers.html).

To run them from a program that has Lape now, see [programs written for Lape](embedding.html#programs-written-for-lape).

## Both together

An Express script can `import` or `use` a Pascal unit, and the other way around:

```pascal file=greeter.pas
unit greeter;
interface
function Greet(const Name: string): string;
implementation
function Greet(const Name: string): string;
begin
  Result := 'Hello, ' + Name;
end;
end.
```

```pascal run
uses greeter
print Greet('Ada')
```

```output
Hello, Ada
```
