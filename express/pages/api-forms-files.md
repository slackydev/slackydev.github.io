# Files

## Ask for a file

```api system/ui/files.xpr
OpenFile SaveFile ChooseFolder LastFolder
```

## Controls

```api system/ui/files.xpr
FileBrowser TFileBrowser -OpenRow -MenuOf -NewFolder -Rename -Erase
```

`FileTree` is with the [trees](api-forms-lists.html#trees).

## Functions

```api system/ui/disk.xpr
ListFolder TFileInfo
FolderExists JoinPath IsFullPath FolderOf NameOfFile ExtensionOf HomeFolder UsualPlaces
FileDate SizeText FitsMask NaturalOrder IconOfFile
MakeFolder RenameFile EraseFile
```
