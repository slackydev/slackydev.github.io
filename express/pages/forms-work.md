# Work that takes long

As long as a handler runs, the windows wait. What takes longer than a moment goes into a job, which has a thread of its own:

```pascal
import 'system/ui.xpr' as *

type
  TSum = class(TJob)
    var Total: Int

    @override
    func Execute()              // in a thread of its own
      for (var i := 0; (i < 1000000) and not self.Cancelled; i += 1) do
        self.Total += i
        if i % 10000 = 0 then self.Progress(Double(i) / 1000000)

var win := Window('Job', 300, 120)
var bar := Progress()
win.Content(Column([bar]))

var job := new TSum()
job.OnProgress(lambda(part: Double)
  bar.Value := part)
job.OnDone(lambda()
  win.Toast('It is ' + job.Total.ToStr()))
job.Start()
win.Run()
```

**Fill in its fields before it starts, and read them in `OnDone`.** Then nothing has to be locked. `OnProgress`, `OnDone` and `OnError` run in the thread of the windows, so they can use the controls.

| | |
|---|---|
| `job.Cancel()` | asks it to stop. `Execute` has to look at `self.Cancelled` |
| `job.Restart()` | starts it anew, as for a search while somebody types |
| `job.ForControl(w)` | cancels it when the control `w` is gone |
| `job.OnError(f)` | gets an error of `Execute` |

For a few lines there is a form without a class:

```pascal
Job(lambda(j: TJob)
  Download(url)).OnDone(lambda()
  win.Toast('There it is')).Start()
```

## Run another program

```pascal
Program_('git', ['status']).OnLine(lambda(line: String)
  log.Post(line)).OnDone(lambda()
  log.Post('Finished')).Start()
```

It gives you what the program prints, line by line. `Program_` has an underscore because `program` is a word of the language.

Members: [jobs and programs](api-forms-work.html).
