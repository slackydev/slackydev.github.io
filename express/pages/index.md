# Express

Express is a statically typed language with Pascal's structure and Python's indentation. It is made as a companion for Free Pascal: a program written in FPC or Lazarus can run Express scripts, share its variables with them and offer them functions. A script can also run by itself, open windows, or become an executable of its own.

```pascal run
type TAnimal = class
  var Name: String

  constructor Create(name: String)
    self.Name := name

  @virtual
  func Speak(): String => '...'

type TCat = class(TAnimal)
  @override
  func Speak(): String => 'Meow'

for var pet in [new TCat('Misty'), new TCat('Felix')] do
  print pet.Name + ' says ' + pet.Speak()
```

```output
Misty says Meow
Felix says Meow
```

## Where to start

| You want to | Read |
|---|---|
| try it | [Build and run](getting-started.html) |
| give somebody a program | [Make an executable](executables.html) |
| run scripts from your FPC or Lazarus program | [Embed Express](embedding.html) |
| learn the language | [The basics](language.html), then the pages below it |
| open windows, with buttons, tables and an editor | [Your first window](forms.html) |
| look up a function | [Built-in functions](api-builtin.html), or the search box |

## What it runs on

| | Runs scripts | JIT compiler | Makes executables | Windows and controls |
|---|---|---|---|---|
| Windows, 64-bit | yes | yes | yes | yes |
| Windows, 32-bit | yes | the low level only | no | yes |
| Linux, x86-64 | yes | yes | yes | yes, on X11 |
| Linux, 32-bit x86 | yes | the low level only | no | yes, on X11 |
| Linux, ARM64 | yes | no | no | yes, on X11 |
| macOS, ARM64 | yes | no | no | written, but not tried on a Mac yet |

Express is still being worked on, and things change quickly. The source is at [github.com/slackydev/Express](https://github.com/slackydev/Express), under the Apache 2.0 licence.
