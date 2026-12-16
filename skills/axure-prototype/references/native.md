# New single-page projects

Confirm fidelity first. Use Python 3.9+ and only the bundled templates. RP 9 uses scripts/build_rp9.py with assets/rp9.zip and accepts box and image. RP 11 uses scripts/build_rp.py with assets/rp11.zip and also accepts field. Template builds are 9.0.0.3740 and 11.0.0.4150 respectively.

Save the editable layout as UTF-8 JSON. This example works with both generators.

```json
{
  "fidelity": "high-fidelity",
  "widgets": [
    {"type":"box","x":0,"y":0,"w":480,"h":120,"bg":"f5f6fa"},
    {"type":"box","x":16,"y":16,"w":448,"h":88,"bg":"ffffff"},
    {"type":"box","x":32,"y":44,"w":76,"h":32,"text":"Order ID","bold":true},
    {"type":"box","x":116,"y":44,"w":216,"h":32,"line":"d9d9d9"},
    {"type":"box","x":348,"y":44,"w":92,"h":32,"text":"Search","bg":"322e96","fg":"ffffff"}
  ]
}
```

- Use only fidelity (wireframe or high-fidelity) and a nonempty widgets array. Changing fidelity alone does not restyle a layout.
- Draw back to front. Start with a full-size background. Supply type, nonnegative x and y from the top left and positive w and h in logical pixels.
- A box supports centered single-line text and boolean bold. Match its background to its parent. Split multiline labels into measured rows.
- For RP 11 replace the empty box with a field and add hint for placeholder text. Set passwords, values, validation and actions in the editor.
- Both accept size (default 14), fg, bg and line as applicable. Colors use six hex digits. Boxes default to no border and fields to a light gray border.
- For image provide src relative to the layout file pointing to a local PNG within the layout directory. Preserve aspect ratio. Never use an entire screenshot.
- Finish groups, masters, rounded corners, dropdowns, checkboxes, dynamic panels, repeaters and navigation in the editor.

From the skill directory, substitute absolute paths and the matching script. First run with `--validate` to check the layout and PNG inputs without writing a project; fix all reported widget errors before generating. Use a fresh output name for each revision.

```powershell
py -3 .\scripts\build_rp9.py "C:\Work\layout.json" --validate
py -3 .\scripts\build_rp9.py "C:\Work\layout.json" "C:\Work\draft.rp"
```

```sh
python3 scripts/build_rp.py "/path/to/layout.json" --validate
python3 scripts/build_rp.py "/path/to/layout.json" "/path/to/draft.rp"
```

Passing validation does not prove the editor can open the project or that the design matches the screenshot. Open the file in the selected editor. Check layers, rename and group as needed. If loading fails, cancel, preserve originals, check template integrity and retry with a new output. If incompatible, draw directly in the editor.
