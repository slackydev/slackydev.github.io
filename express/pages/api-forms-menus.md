# Menus and dialogs

## Commands

```api system/ui/command.xpr
Command SubMenu Separator
TCommand
FindShortcut ShowKeys
```

```api system/ui/widget.xpr
ProgramCommands
```

## Dialogs

```api system/ui/popup.xpr
Alert Confirm Choose Prompt Dialog
TDialog -MakeButton -FirstFocus -Finish -ShowAlone -ButtonOf
```

`OpenFile`, `SaveFile` and `ChooseFolder` are with the [files](api-forms-files.html).

## Beside the clock

```api system/ui/tray.xpr
TrayIcon TTrayIcon -OpenMenu
Notify IconImage
```
