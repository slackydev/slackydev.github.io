# The editor

It has all of [`TTextView`](api-forms-fields.html#ttextview) as well: `Text`, `Selected`, `Undo`, `Caret`.

```api system/ui/editor.xpr
Editor TEditor -AllWords -EndCompletion -AfterMove -AddMark -Indent -IsBlankLine -CaretLines -KeepStarts -OpensBlock
Suggest TSuggestion
ExpressLanguage PascalLanguage LanguageOf
TLanguage
TWordSet +Create
```

```api system/ui/text.xpr
TSpans -Starts -Skip -Clear
```

## The text of an editor

```api system/ui/document.xpr
TDocument +Create -Marks -Views -Tell -Push -Fit
TPos TCaret
```

## A log

```api system/ui/log.xpr
Log TLog
```
