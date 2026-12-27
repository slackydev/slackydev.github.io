# The Express documentation

The pages are written in `pages/*.md`. The HTML files, `assets/search.json` and the pictures in `img/` are made from them, and are committed because the site is served as it is.

```bash
pip install markdown

# run the examples, and write what they print and the pictures of the windows
python3 tools/check.py --express ../../Express/main64 --update

# make the HTML
python3 tools/build.py --express ../../Express
```

- **`check.py`** runs each example that is marked with `run` or `shot`, with an Express that you have built. Without `--update` it only says what is different now. Name pages behind it to check only these. Each kind of block is explained at the top of the file.
- **`build.py`** makes the pages, and reads the reference out of the comments in the sources of Express. It names each link, picture and name that leads nowhere. A new page goes into the list `LINES` at its top.
- **`api.py`** prints what it finds in a source file.

`simba.png`, `chat.png` and `paint.png` are from `docs/pictures` in the Express repository.

The font is Overpass, under the licence in `assets/overpass-LICENSE.txt`.
