# START HERE - Midnight Studio Theme & Icon Pack

Original dark color system for developers and makers. Includes 4 theme targets,
a measured color specification and 48 hand-authored SVG icons.

## Install

### VS Code (local extension, no marketplace needed)
1. Create `%USERPROFILE%\.vscode\extensions\midnight-studio-1.0.0\themes\`.
2. Copy `themes/midnight-studio-vscode.json` into that `themes` folder.
3. Create `package.json` beside `themes` with:
   `{"name":"midnight-studio","displayName":"Midnight Studio","version":"1.0.0","engines":{"vscode":"^1.70.0"},"contributes":{"themes":[{"label":"Midnight Studio","uiTheme":"vs-dark","path":"./themes/midnight-studio-vscode.json"}]}}`
4. Reload VS Code, then Ctrl+K Ctrl+T -> Midnight Studio.

### Windows Terminal
Open Settings -> JSON. Paste `themes/midnight-studio-windows-terminal.json` as an
entry inside `"schemes": [ ... ]`, then set `"colorScheme": "Midnight Studio"`.

### Any website / web app
Copy `themes/midnight-studio.css` into your project and use the `--ms-*` variables.

### Obsidian
Copy `themes/midnight-studio-obsidian.css` into `<vault>/.obsidian/snippets/` and enable it.

### Icons
Open `icons/icon-sheet.html` in a browser to preview all 48 icons. Use any
`icons/*.svg` inline or as an image. They inherit `currentColor` when inlined.

## Files
| Path | Description |
| --- | --- |
| themes/midnight-studio-vscode.json | VS Code workbench + syntax theme |
| themes/midnight-studio-windows-terminal.json | Windows Terminal ANSI scheme |
| themes/midnight-studio.css | Web CSS variables & syntax classes |
| themes/midnight-studio-obsidian.css | Obsidian CSS snippet |
| icons/*.svg | 48 original geometric line icons |
| icons/icon-sheet.html | Visual index of all icons |
| 01_Color_Specification.pdf | Palette, WCAG contrast ratios & install guide |
| LICENSE.txt | Usage license |
