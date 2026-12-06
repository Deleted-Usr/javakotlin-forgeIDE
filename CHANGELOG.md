# Changelog

All notable changes to ForgeIDE are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/).

## Unreleased

### Added

#### Themes
- New Godot Dark editor theme. Syntax highlighting and editor UI colours based off of Godot 4.7.2's editor theme.

## [1.5.0] - 2026-12-06

### Added

- The full Python plugin. Featuring:
  - Syntax highlighting for `.py` files 
  - Python language settings 
  - Running Python files/projects via the python interpreter of your choice 
  - Full doc-string rendering using Forge's inline documentation comment model
  - Custom python file icons for both the bundled atom icons, and Forge's in-house icons
    - Type icons for classes, abstract classes, `Protocol`s, enums, records (`@dataclass`, `NamedTuple`) and
    exceptions, drawn in Atom Material's style and Python's colours
    - Atom icons for `requirements.txt`, `pyproject.toml`, `Pipfile`, `.python-version`, `pytest.ini` and `py.typed`,
    and folder icons for `__pycache__`, virtual environments and `env`

#### Examples
- **Forge Quest - Python**: a small text adventure played in Forge's console, using only Python's standard library.

#### Projects
- A searchable Recent Projects dialog under File, with an optional startup setting, project creation/opening,
and removal from recent history without deleting files.
- Projects now hide `.idea` by default instead of `.forge`

#### Editor
- The editor now paints a thin vertical line guide spanning opening and closing brackets. This can be turned on and off
in a new settings option under Settings → General → Editor defaults → “Show indent guides between brackets”.
- Syntax highlighting for GLSL shaders in every project: built-in types and constructors, qualifiers, `layout(...)`
arguments, interface blocks, structs, `gl_` built-ins, preprocessor directives and comments. `.glsl`, the Vulkan stage
extensions (`.vert`, `.frag`, `.comp`, `.rgen`, ...) and `.vsh`/`.fsh`/`.gsh` open as GLSL by default.
- GLSL is now a recognised language in markdown documents and is highlighted correctly in a rendered markdown preview.
- Doxygen syntax (`@p`, `@b`, `@code`, `@brief`, `@pre`, formulas `@f$`, `@f[`, etc...) is now fully supported in the
inline documentation comments rendering system.

#### Workbench & UI
- The status bar now shows the project's lines of code, leaving out comments and blank lines. Its tooltip shows the full
breakdown. It updates when a file is saved, created or deleted.
- Major run configurations dialog redesign:
  - The dialog now ends with "What Forge will run": the real command for the current settings, updated as the config is
  being typed.
  - Hovering over sections of the final command will highlight certain parts of the dialog that correspond to what is
  in the command.
  - Language-specific run configuration options
- Folders can now be compacted in the project explorer: right-click a folder and tick "Compact Nested Folders" to show
chains of single folders on one row, such as `ui.editor.guides`. The choice is per folder, applies to the folders
beneath it, and is saved with the project workspace.
- Java and Kotlin files show what they declare in their icon: class, abstract class, final class, sealed class,
interface, enum, record, annotation, Kotlin object or exception. Files are read in the background as they appear, and
icons update when a file is saved or changed.
- File icon sets. Forge now ships with icons from Atom Material Icons (MIT), and Forge's own drawn icons fill in anything a
set doesn't cover. Your own sets go in `~/.forge/icon-sets`: each is a folder of SVGs plus an `icon-set.properties`
file, with optional `_dark` variants.
  - Atom Material's own icons for Java and Kotlin types, with Kotlin's distinct set and IntelliJ's final-class
  marker (icons can be layered: `class.svg + finalMark.svg`).
  - Folder icons chosen by name with IntelliJ-style regex patterns, so `src`, `tests`, `docs`, `out`, `libs`, `.idea`
  and others each get their own icon. Folders have open and closed versions, and the project root has its own icon.
  - A `.forge` folder icon of Forge's own: the anvil and ingot from the app icon, in Atom Material's folder shape.

#### Settings
- A new Settings → File Types page chooses which extensions open as GLSL, JSON, TOML or Markdown, such as adding `.vs`
and `.fs` for shaders. Open files are re-highlighted when the settings are applied
- A new default markdown tab view setting under Settings → General → Editor defaults → "Default markdown view"
- Settings → Theme → File icons chooses the icon set and applies it straight away. A Reload button picks up new or
changed sets in `~/.forge/icon-sets`.

#### Backend
- Language API:
  - `RunOptionsPage.java`: An interface that allows languages to provide custom run configuration options while keeping
  the same core 4 elements: an entry point, program arguments, a working directory, and environment variables.
  - `CommandLine.java`: A builder that every toolchain uses to build their terminal commands. Included so commands can
  be visualised in the run configurations dialog.
  - `Language.declarationKind(file, text)` and `DeclarationKind`: a language says what type a file declares, for its
  icon. `TopLevelCode` strips comments, strings and bodies so a few patterns are enough to answer.
  - `DeclarationKind` gained `STRUCT`, `UNION` and `NAMESPACE`, and `TopLevelCode.withoutCommentsAndStrings()` is
  public for languages whose braces don't all open a body.
  - Lexer now has a new default method `docCommentMarkdown(comment)`. It calls the existing `DocCommentMarkdown.toMarkdown`,
  so Java, Kotlin, Rust and C++ behave exactly as before. EditorTab.setLexer hands that method to DocCommentModel, which 
  uses it instead of calling the converter directly.

#### Language plugins
- C++: Headers show what they declare in their icon: class, abstract class (one with a pure virtual method), final
class, struct, union, enum, exception, or a namespace named after the file. Types inside namespaces are found, and
`snake_case` file names match `PascalCase` types. The C++ icons were drawn for Forge in Atom Material's style.
- C++: Syntax highlighting for CMake: `CMakeLists.txt` and `.cmake` files now colour commands, keyword arguments,
variable references, generator expressions, strings, bracket arguments and comments
- Rust: Syntax highlighting now uses the same kinds of colours as JetBrains RustRover. 8 new values were added to 
`TokenType.java`: `FIELD`, `CONSTANT`, `ENUM_MEMBER`, `MACRO`, `LIFETIME`, `MODULE`, `PRIMITIVE_TYPE` and `MUTABLE_VARIABLE`.
These are not Rust-specific, so more language plugins can use them in the future. 

### Changed
- Open tabs, the selected tab, tool-window layout, and the active run selection are now saved in each project's `.forge/workspace.json`
when switching, closing, or exiting. The previous global session state is migrated automatically.

### Fixed
- The rendered markdown preview now allows scrolling when the mouse is sitting inside a code block

## [1.4.0] - 2026-10-20

This release focuses on a more distinct editor pane and gutter, custom themes, and small QOL changes.

### Added

#### Examples
- **Forge Census - Rust**: a line-of-code counter showing off the Rust plugin, with a console program and an
egui window that is turned on by a Cargo feature.

#### Editor
- FlatLaf-backed scroll pane UI that smooths ordinary mouse-wheel clicks with an eased glide animation 
- Full syntax highlighting for Markdown, Json, and Toml file types
- Language documentation comments (Javadoc, KDoc, Rustdoc, Doxygen) now have in-line rendering using `MarkdownView`
- Colour swatches now appear next to declared colours in the Editor Gutter

#### Themes
- **Custom themes**: JSON documents in `~/.forge/themes` that start from a built-in theme (`base`) and change its
FlatLaf UI defaults (`swing`) and token colours (`tokens`). They appear in the theme list beside the built-in themes.
- The Theme settings page can create a new theme as a copy of the current one, open a theme's document in the editor,
reload the documents, and browse the look and feel's UI keys. Problems in a document are listed there and in the Console.
- Saving a theme document in Forge's editor re-applies it straight away; a document with a mistake keeps the last good
version on screen.

### Changed
- Removed the legacy Markdown API (`MarkdownToHtml.kt`, `MarkdownPreviewPanel.kt`), `MarkdownTab.kt` now lives
under the `ui.editor.tabs` package.
- Themes share a `Theme` interface (`AppTheme` for built-in themes, `CustomTheme` for documents), and
`SettingsService.getTheme()` is replaced by `getThemeId()`: a saved theme id that matches no theme is now kept rather
than reset, so a custom theme with a broken document comes back once it is fixed.
- The status bar shows the theme actually applied, with the document's path in its tooltip for a custom theme
- The tab gutter now delegates painting to subclasses instead of painting directly from `paintComponent`
- Turn `ForgeIconGenerator.java` into a `.kts` Kotlin Script (`forge_icon_generator.kts`)

## [1.3.2] - 2026-10-20

A hotfix release so the Rust plugin actually loads.

### Changed
- Language plugins whose provider class is shadowed by a class inside ForgeIDE are now reported in the Console
instead of being silently ignored.

### Fixed
- The Rust plugin did not appear in the New Project dialog: the 1.3.1 release was packaged with a stale `ForgeIDE.jar`
that still contained the old built-in Rust placeholder, which shadowed the plugin's own provider.
- Fixed a bug in `RevealInFilesAction.java` where the explorer would open, but not to the correct directory, for
paths containing spaces.

## [1.3.1] - 2026-10-11

Rust is now officially supported by ForgeIDE! (as well as a small backend utility addition)

### Added
- The full Rust plugin featuring syntax highlighting for `.rs` files, Rust language settings, and building, compiling, and running
Rust projects via Cargo.

#### Backend
- A small utility that allows the IDE backend to print stuff to Forge's own console.

## [1.3.0] - 2026-10-10

This release focuses on editor completeness, making the application feel like something a developer can actually use for smaller projects
with various small additions and feature refinements.

### Added

#### Editor
- Syntax highlighting now highlights TODO comments in the selected theme's colour (this includes TODOs across multiple lines)
- Added a custom markdown renderer for rendering `.md` files in Markdown Tabs
- A custom icon is shown on the taskbar and in the top left corner of the application
- A custom Forge splash screen now shows before the IDE opens, displaying bootstrap stages and an animated anvil
- New **Tokyo Night** and **Cappuccin** editor themes
- Editor | Split | Preview buttons in a header above markdown tabs, allowing a user to view just code, a split, or just the
markdown preview in the code editor panel

#### Bottom Tool Window
- A TODO tool window to complement the TODO highlighting that shows all TODOs within a project (similar to IntelliJ)

#### Build
- Added shell and bash scripts under `packaging/executable` and `packaging/icon` that handle on-the-fly icon generation and executable building
- `syncDistLibraries` Gradle task that makes the distribution's `libs/` contain exactly the runtime dependencies Gradle resolved
- Added the `org.jetbrains:markdown:0.7.9` implementation to the `build.gradle.kts` to handle markdown parsing

#### Distributions
- Forge's `.exe` launcher now embeds and displays a custom `forge.ico` icon file

### Changed
- The minimap now shows on the left side of the textpane's scrollbar instead of the right
- JSON persistence (IDE and project settings, IDE sessions, metadata and run configs) are now fully converted to Kotlin, using the
`kotlinx.serialization` package and `kotlinx-serialization-json` plugin
- The settings window now uses a sidebar/card layout instead of tabs, with project language pages grouped under Project 
and a dedicated footer for Apply/Cancel.
- The TODO and console window share the same bottom tool window, a card layout handles switching.
- Changed the style/look and feel of editor tabs to have a custom FlatLaf-backed tab strip UI with rounded selected cards 
and accent selection indicators

### Fixed
- The `.exe` actually closes when using the `[X]` button in the top right corner
- The system theme option now creates an instance of the system laf instead of directly installing it when loading the
`AppTheme.java` enum.
- `RevealInFilesAction.java` now uses platform-specific commands to open the OS file explorer


## [1.2.0] - 2026-10-03

This release focuses on small editor improvements, quality of life additions, and minor 
bug fixes.

### Added

#### Editor
- Minimap beside each code editor, with a visible-region band. Toggles under **Settings → General → Editor defaults**.

#### Project Tree
- "New Class" dialog (`Ctrl+N`, and **New Java Class...** in the project tree's context menu) for choosing what kind of file to create. Java offers class, 
interface, record, enum, annotation, exception and compact source file; Kotlin and C++ have their own sets. Each kind has an IntelliJ-style icon. Files 
created in the tree get the right `package` line.

#### Backend
- Language API: `Language.fileTemplates()` lets a language plugin supply its own dialog contents, and `Language.fileIcon()` 
its own file icon.

#### Build
- `installPlugins` Gradle task that builds the Kotlin and C++ plugins and replaces the copies in `~/.forge/plugins`.
- `buildLibraries` Gradle task that builds the external libraries (FlatLaf, Jackson) and copies them into a `dist/libs` folder

#### Distributions
- Releases now ship with an Uber Jar file labeled `ForgeIDE-Fat.jar`
- Releases now include a separate zip containing language plugins

### Changed
- Updated Gradle version from 9.6.0 to 9.7.1
- Updated Jackson Core and Databind from 3.2.2 to 3.2.3
- File icons for source files now come from the installed language plugins rather than a list built into the IDE, so a new plugin's files are recognised 
automatically.
- Updated language plugin versions from 1.0.0 to 1.1.0
- Added a version number (`1.2.0`) to `build.gradle.kts`

### Fixed
- Changed the distribution `.jar`s in `libs/` to hold the Jackson Core and Databind 3.2.3 jars instead of the 3.1.5 jars

## [1.1.0] - 2026-09-26

This release focuses on a much richer editor, an IntelliJ-style workbench that
remembers its layout, multi-item file management in the project tree, and a
full move to the Gradle build system.

### Added

#### Editor
- Code folding, with fold arrows in the gutter.
- Breakpoint toggling and change markers (added/modified lines) in the gutter.
- Bracket matching, a custom caret, and improved selection painting.
- Painted editor tab strip with file icons and drag-to-reorder tabs.
- Breadcrumb bar above the editor showing the current file's location in the project.
- Editor font family setting, including a bundled monospaced font.

#### Workbench and UI
- Dark theme (`ForgeDarkLaf`).
- Metal and System look-and-feel options.
- Vertical tool window stripe beside the editor for toggling the Project and Console tool windows.
- Shared tool window headers for the Project and Console panels.
- Console **Clear** and **Hide** actions, a right-click context menu, and an empty-state placeholder.
- Toolbar, status bar, and console can each be shown or hidden.
- Workbench layout (project panel width, console height, visible panels) is saved with the session and restored on the next launch.
- Status bar feedback after saving, and elapsed-time display for running tasks.
- Themed vector icons for the editor toolbar, with tooltips and accessible names.

#### Project tree
- Multi-select support for tree items.
- **Move** action (`F6` or context menu) and drag-and-drop moves, with folders expanding on hover while dragging.
- Inline rename with `F2`.
- Speed search: start typing to jump to matching items.

#### Examples
- **Forge Blocks - Kotlin**: a playable falling-block game showing off the Kotlin language plugin.

#### Build
- Root `buildAllJars` Gradle task that builds the IDE and all plugin jars.

### Changed
- **The project now builds with Gradle.** Dependencies are declared in
  `build.gradle.kts` instead of `libs/`, and resources moved from `res/` to
  `src/main/resources`.
- The C++ and Kotlin language plugins are now Gradle subprojects under
  `modules/` (`forge-lang-cpp`, `forge-lang-kotlin`), and packaging scripts
  were updated to match.
- Copy Path, Delete, and Open now work on every selected item, with errors
  gathered into a single report. Rename is limited to a single item.
- Run, Build, and Clean now report their real result (success, failure, or
  cancelled) in the status bar instead of immediately resetting to "Ready".
- Saving returns focus to the editor, and **Save All** handles untitled tabs
  without changing the selected tab.
- The console automatically comes into view when output appears or a process is waiting for input.
- The project tree now uses FlatLaf styling instead of hard-coded row heights and borders.
- File icons are cleaner (a filled page with a cut-out label), and the Java icon colour matches the dark palette.
- Run configuration UI classes moved into their own package.
- The editor component was renamed to `ForgeEditorPane`.

### Fixed
- Packaged jars now include the Java language service descriptor and a `Main-Class` manifest entry.
- The bundled editor font now loads from the classpath, so it works in packaged builds.
- Stopping a process now also stops its child processes, so builds and runs no longer leave background tasks behind.
- The System look-and-feel is installed correctly, and falls back to Metal if the platform theme cannot be loaded.

[1.1.0]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.0.0...v1.1.0
[1.2.0]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.1.0...v1.2.0
[1.3.0]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.2.0...v1.3.0
[1.3.1]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.3.0...v1.3.1
[1.3.2]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.3.1...v1.3.2
[1.4.0]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.3.2...v1.4.0
[1.5.0]: https://github.com/Deleted-Usr/javakotlin-forgeIDE/compare/v1.4.0...v1.5.0
