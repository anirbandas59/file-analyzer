# File Analyzer — Phase 1 Codebase Audit
**Status**: ✅ COMPLETE
**Date**: 2026-02-27
**Purpose**: Integration contract documenting every class, method, signal, callback, and data structure for Phase 2+ implementation.

---

## Application Bootstrap Flow

### Entry Point: `src/main.py`
**Purpose**: Initialize Qt application, load theme, restore window geometry, start event loop.

**Flow**:
1. `FileAnalyzerLogger` singleton initialized
2. `SettingsManager` singleton initialized (loads `~/.fileanalyzer/settings.json`)
3. `QApplication` created with "Fusion" style
4. Theme loaded via `theme_manager.apply_theme()`
5. `MainWindow` created and shown
6. Event loop started via `app.exec()`

**Key Methods**:
- `main()` → None - Entry point
- `shutdown_handler()` → None - Cleanup on exit (logs, settings)

**Signals/Connections**:
- `app.aboutToQuit.connect(on_app_exit)` - Save window geometry before exit

**Data Flow**:
- `settings.get_theme()` → `str` ("light" or "dark")
- `settings.get_window_geometry()` → `dict` with keys: `width`, `height`, `x`, `y`, `maximized`
- `settings.get_last_directory()` → `str` (path)

---

## Core Data Models

### `src/utils/file_utils.py`
**Purpose**: File system operations and utilities.

#### Public Functions (Utility Layer)

| Function | Signature | Returns | Purpose |
|----------|-----------|---------|---------|
| `format_size()` | `(size_bytes: int)` | `str` | Convert bytes to human-readable (e.g., "1.23 MB") |
| `get_file_type()` | `(file_path: str)` | `str` | Get file extension uppercase (e.g., "PDF", "TXT") |
| `scan_directory()` | `(directory_path: str, recursive: bool)` | `tuple[list[dict], int]` | Scan directory, return files + total_size |
| `get_directory_size()` | `(directory_path: str)` | `int` | Calculate total directory size in bytes |

**File Info Dictionary Structure**:
```python
{
    "name": str,           # Just filename
    "path": str,          # Full path to file
    "size": int,          # Size in bytes
    "modified": datetime, # File modification time
    "type": str           # File extension (uppercase, no dot)
}
```

**Error Handling**: All functions silently skip inaccessible files/dirs (returns empty list or 0).

---

### `src/models/file_system_model.py`
**Purpose**: Qt data model for file table widget.

#### Class: `FileSystemTableModel(QAbstractTableModel)`

**Constructor**:
```python
def __init__(self) → None
```

**Properties**:
- `headers: list[str]` = `["Name", "Size", "Modified", "Type"]`
- `files: list[dict]` - Current displayed files (filtered)
- `original_files: list[dict]` - Unfiltered file list
- `filter_text: str` - Current filter text

**Public Methods**:

| Method | Signature | Returns | Qt Signal | Purpose |
|--------|-----------|---------|-----------|---------|
| `rowCount()` | `(parent=QModelIndex())` | `int` | — | Return number of rows (file count) |
| `columnCount()` | `(parent=QModelIndex())` | `int` | — | Return number of columns (4) |
| `data()` | `(index: QModelIndex, role=DisplayRole)` | `QVariant` | — | Return cell data for display/formatting |
| `headerData()` | `(section: int, orientation, role)` | `QVariant` | — | Return header text |
| `sort()` | `(column: int, order: SortOrder)` | `None` | `layoutAboutToBeChanged`, `layoutChanged` | Sort data by column |
| `update_data()` | `(files: list[dict])` | `None` | `layoutAboutToBeChanged`, `layoutChanged` | Replace file list (applies filter if set) |
| `apply_filter()` | `()` | `None` | — | Filter `original_files` by `filter_text` |

**Qt Signals Inherited from QAbstractTableModel**:
- `layoutAboutToBeChanged` - Emitted before layout changes
- `layoutChanged` - Emitted after layout changes
- `headerDataChanged` - Emitted when header changes

**Data Role Behaviors**:
- `DisplayRole`: Returns formatted cell text (sizes via `format_size()`)
- `BackgroundRole`: Alternating row colors (light grey/white)
- `TextAlignmentRole`: Right-aligned for size column, left for others
- `Modified` field: Formatted as `"%Y-%m-%d %H:%M"`

---

## Settings & Configuration

### `src/utils/settings.py`
**Purpose**: Persist and retrieve application settings.

#### Class: `SettingsManager` (Singleton)

**Constructor & Initialization**:
```python
def __init__(self) → None
```
- Creates `~/.fileanalyzer/` directory
- Loads `settings.json` (or uses defaults + backup)
- Auto-merges missing keys with defaults

**Default Settings Structure**:
```python
{
    "version": "1.0.0",
    "theme": "light",  # or "dark"
    "last_directory": str,  # Home by default
    "recent_directories": list[str],  # Max 10 items
    "max_recent_directories": 10,
    "window": {
        "width": 1024,
        "height": 768,
        "maximized": False,
        "x": 100,
        "y": 100
    },
    "scan": {
        "include_hidden": False,
        "follow_symlinks": False,
        "max_file_size_mb": 1000,
        "timeout_seconds": 30
    },
    "display": {
        "show_file_extensions": True,
        "date_format": "%Y-%m-%d %H:%M:%S",
        "size_format": "auto"
    },
    "performance": {
        "cache_enabled": True,
        "max_cache_size_mb": 100,
        "background_scanning": True
    },
    "logging": {
        "level": "INFO",
        "keep_logs_days": 30,
        "console_output": True
    },
    "last_updated": ISO datetime string
}
```

**Public Methods**:

| Method | Signature | Returns | Purpose |
|--------|-----------|---------|---------|
| `get()` | `(key: str, default=None)` | `Any` | Get setting via dot notation (e.g., "window.width") |
| `set()` | `(key: str, value: Any)` | `bool` | Set setting via dot notation, auto-create nested dicts |
| `save()` | `()` | `bool` | Write settings to JSON + backup |
| `get_theme()` | `()` | `str` | Get current theme ("light" or "dark") |
| `set_theme()` | `(theme: str)` | `None` | Set theme, auto-save |
| `get_recent_directories()` | `()` | `list[str]` | Get recent dir list (most recent first) |
| `add_recent_directory()` | `(path: str)` | `None` | Add dir to top of recent list (auto-save) |
| `get_last_directory()` | `()` | `str` | Get last accessed directory |
| `set_last_directory()` | `(path: str)` | `None` | Set and save last accessed directory |
| `get_window_geometry()` | `()` | `dict` | Get window size/position |
| `set_window_geometry()` | `(width, height, x, y, maximized)` | `None` | Save window state |
| `get_scan_settings()` | `()` | `dict` | Get scan configuration |
| `set_scan_setting()` | `(key: str, value)` | `None` | Set individual scan setting |
| `reset_to_defaults()` | `()` | `None` | Clear all settings, reload defaults |
| `export_settings()` | `(file_path: str)` | `bool` | Export settings to JSON file |
| `import_settings()` | `(file_path: str)` | `bool` | Import settings from JSON file |
| `get_all_settings()` | `()` | `dict` | Return full settings dict copy |
| `cleanup_old_settings()` | `()` | `None` | Delete backup files older than 5 backups |

**File Locations**:
- Settings: `~/.fileanalyzer/settings.json`
- Backup: `~/.fileanalyzer/settings_backup.json`

**Global Instance**: `settings = SettingsManager()`

---

## Logging System

### `src/utils/logger.py`
**Purpose**: Comprehensive logging to file and console.

#### Class: `FileAnalyzerLogger` (Singleton)

**Constructor & Initialization**:
```python
def __init__(self) → None
```
- Creates `logs/` directory
- Sets up 3 handlers: file (DEBUG), console (INFO), error file (ERROR+)
- Auto-rotates files at 10MB (file handler), 5MB (error handler)

**Log Levels**: DEBUG → INFO → WARNING → ERROR → CRITICAL

**Public Methods**:

| Method | Signature | Returns | Purpose |
|--------|-----------|---------|---------|
| `debug()` | `(message: str)` | `None` | Log debug (file only) |
| `info()` | `(message: str)` | `None` | Log info (file + console) |
| `warning()` | `(message: str)` | `None` | Log warning (file + console) |
| `error()` | `(message: str, exception=None)` | `None` | Log error with optional exception traceback |
| `critical()` | `(message: str, exception=None)` | `None` | Log critical error with traceback |
| `log_performance()` | `(operation: str, duration: float, details=None)` | `None` | Log perf metrics ("PERFORMANCE \| ...") |
| `log_file_operation()` | `(operation: str, path: str, success=True, details=None)` | `None` | Log file ops ("FILE_OP \| ...") |
| `log_ui_action()` | `(action: str, component: str, details=None)` | `None` | Log UI interactions ("UI_ACTION \| ...") |
| `log_memory_usage()` | `(component: str, memory_mb: float)` | `None` | Log memory usage |
| `log_scan_results()` | `(path: str, file_count: int, total_size: int, duration: float)` | `None` | Log scan completion |
| `log_startup()` | `(version: str)` | `None` | Log app startup with Python/platform info |
| `log_shutdown()` | `()` | `None` | Log app shutdown |
| `get_log_files()` | `()` | `list[Path]` | Get all log files in `logs/` |
| `cleanup_old_logs()` | `(days: int = 30)` | `None` | Delete logs older than N days |

**File Locations**:
- Log directory: `logs/`
- Daily log: `logs/fileanalyzer_YYYYMMDD.log`
- Error log: `logs/errors_YYYYMMDD.log`

**Global Instance**: `logger = FileAnalyzerLogger()`

---

## UI Components

### `src/ui/file_table.py`

#### Class: `FileTableView(QTableView)`

**Constructor**:
```python
def __init__(self) → None
```
- Creates `FileSystemTableModel` and sets it
- Enables sorting, multi-select rows, alternating colors
- Sets up header column resize modes (first column stretched, others fit content)
- Initial sort by column 0 (Name) ascending

**Properties**:
- `model: FileSystemTableModel` - The underlying data model
- `scanner_thread: ScannerThread | None` - Background scanning thread

**Public Methods**:

| Method | Signature | Returns | Emits | Purpose |
|--------|-----------|---------|-------|---------|
| `update_files()` | `(path: str, full_scan=False)` | `None` | (via scanner) | Start background scan thread |
| `on_files_scanned()` | `(file_list, total_size, scan_time)` | `None` | `files_ready` | Handle scan completion, update model |
| `filter_files()` | `(text: str)` | `None` | — | Filter table by search text |

**Qt Signals**:
- `files_ready(list, int, float)` - Emitted when scan completes. Args: `(files, total_size, scan_time)` |

---

#### Class: `ScannerThread(QThread)`

**Constructor**:
```python
def __init__(self, path: str, full_scan: bool = False) → None
```

**Public Methods**:

| Method | Signature | Returns | Emits | Purpose |
|--------|-----------|---------|-------|---------|
| `run()` | `()` | `None` | `files_ready` | (Override) Call `scan_directory()`, emit signal |

**Qt Signals**:
- `files_ready(list, int, float)` - Args: `(file_list, total_size, scan_time)` where `scan_time` is duration in seconds

---

### `src/ui/directory_tree.py`

#### Class: `DirectoryTreeView(QTreeView)`

**Constructor**:
```python
def __init__(self) → None
```
- Creates `QStandardItemModel` with root at home directory
- Single selection, rows only
- Populates first-level subdirectories

**Properties**:
- `model: QStandardItemModel` - Tree model
- `path_dict: dict` - Maps QModelIndex → path strings

**Public Methods**:

| Method | Signature | Returns | Emits | Purpose |
|--------|-----------|---------|-------|---------|
| `populate_tree()` | `(root_path=None)` | `None` | — | Clear + rebuild tree from root |
| `set_root_directory()` | `(root_path: str)` | `bool` | — | Set new root (validates path exists + readable) |
| `populate_subdirectories()` | `(parent_item, parent_path)` | `None` | — | Add subdirs to tree item (recursive lazy load on expand) |
| `on_directory_clicked()` | `(index: QModelIndex)` | `None` | `directory_selected` | Handle tree selection |
| `get_selected_path()` | `()` | `str \| None` | — | Get currently selected directory path |
| `get_root_path()` | `()` | `str` | — | Get tree root path |

**Qt Signals**:
- `directory_selected(str)` - Emitted when user clicks a directory. Arg: path string

---

### `src/ui/main_window.py`

#### Class: `MainWindow(QMainWindow)`

**Constructor**:
```python
def __init__(self) → None
```
- Loads theme from settings
- Creates horizontal splitter: left (30%) directory tree, right (70%) tabbed content
- Sets up 3 tabs: Files, Charts, Management
- Creates header with title + theme toggle
- Creates status bar
- Restores window geometry from settings

**Properties**:
- `current_scan_path: str` - Currently selected/scanned directory
- `splitter: QSplitter` - Left/right panel splitter
- `left_panel: TitleCard` - Left panel with directory tree
- `right_panel: CardWidget` - Right panel with tabs
- `tab_widget: QTabWidget` - Tabs (Files, Charts, Management)
- `directory_tree: DirectoryTreeView` - Tree widget
- `file_table: FileTableView` - File table (in Files tab)
- `search_input: QLineEdit` - Search box
- `recent_dirs_combo: QComboBox` - Recent dirs dropdown
- `visualization_dashboard: VisualizationDashboard` - Charts tab
- `management_dashboard: ManagementDashboard` - Management tab
- `status_label: QLabel` - Status bar text
- `theme_toggle_btn: ModernButton` - Dark/Light toggle

**Public Methods**:

| Method | Signature | Returns | Purpose |
|--------|-----------|---------|---------|
| `on_directory_selected()` | `(path: str)` | `None` | Handler: tree selection → save to settings, scan |
| `on_browse_clicked()` | `()` | `None` | Handler: browse button → file dialog → set root |
| `on_scan_clicked()` | `()` | `None` | Handler: scan button → full rescan current path |
| `on_search_text_changed()` | `(text: str)` | `None` | Handler: search input → filter table |
| `on_file_type_clicked()` | `(file_type: str)` | `None` | Handler: viz bar click → filter by type |
| `on_dashboard_drill_down()` | `(path: str, filter_data: dict)` | `None` | Handler: dashboard drill → filter or navigate |
| `on_files_ready()` | `(files, total_size, scan_time)` | `None` | Handler: scan complete → update dashboards + status |
| `update_status()` | `(message: str)` | `None` | Update status bar text |
| `toggle_theme()` | `()` | `None` | Swap light ↔ dark, save setting |
| `update_title_style()` | `()` | `None` | Re-apply title color based on theme |
| `setup_recent_directories()` | `()` | `None` | Populate recent dirs dropdown |
| `on_recent_directory_selected()` | `(display_text: str)` | `None` | Handler: recent dir dropdown → scan |

**Signal Connections** (in constructor):
```python
self.directory_tree.directory_selected.connect(self.on_directory_selected)
self.file_type_bar.bar_clicked.connect(self.on_file_type_clicked)
self.visualization_dashboard.drill_down_requested.connect(self.on_dashboard_drill_down)
self.file_table.files_ready.connect(self.on_files_ready)
self.search_input.textChanged.connect(self.on_search_text_changed)
self.recent_dirs_combo.currentTextChanged.connect(self.on_recent_directory_selected)
self.browse_button.clicked.connect(self.on_browse_clicked)
self.scan_button.clicked.connect(self.on_scan_clicked)
self.theme_toggle_btn.clicked.connect(self.toggle_theme)
```

---

## Theme System

### `src/ui/themes/design_system.py`

**Purpose**: Central design token definitions.

#### Enum: `ColorRole`

Semantic color roles (PRIMARY, SECONDARY, ACCENT, SUCCESS, WARNING, ERROR, INFO, BACKGROUND, SURFACE, TEXT_PRIMARY, BORDER, HOVER, PRESSED, etc.)

#### Dataclass: `ColorPalette`

Complete color set with ~40+ color fields:
- Primary/Secondary/Accent colors + variants
- Surface colors (background, surface, container, hover)
- Text colors (primary, secondary, tertiary, inverse, disabled)
- Semantic colors (success, warning, error, info)
- Borders and outlines
- Interactive states (hover, pressed, disabled, focus)
- Chart-specific colors

#### Class: `LightThemePalette`

Static method:
```python
@staticmethod
def get_palette() -> ColorPalette
```
Returns light theme palette (blue primary, teal secondary, orange accent).

#### Class: `DarkThemePalette`

Same structure as light theme (presumably with dark colors).

---

## Data Structures & Flow Summary

### File Scanning Pipeline

```
User clicks "Scan Directory"
    ↓
MainWindow.on_scan_clicked()
    ↓
FileTableView.update_files(path, full_scan=True)
    ↓
ScannerThread.run()
    ├─ scan_directory(path) → (file_list, total_size)
    └─ emit files_ready(file_list, total_size, scan_time)
    ↓
FileTableView.on_files_scanned()
    ├─ FileSystemTableModel.update_data(file_list)
    ├─ model.sort() [re-apply current sort]
    ├─ Emit files_ready signal
    └─ Update visualization_bar.update_data(file_list)
    ↓
MainWindow.on_files_ready()
    ├─ VisualizationDashboard.update_data(files, path)
    └─ ManagementDashboard.update_data(files)
    ↓
Status bar updated with scan results
```

### File Filtering Pipeline

```
User types in search input
    ↓
MainWindow.on_search_text_changed(text)
    ↓
FileTableView.filter_files(text)
    ├─ model.filter_text = text
    └─ model.layoutChanged.emit()
    ↓
Table re-renders with filtered rows
```

### Theme Toggle Pipeline

```
User clicks theme toggle button
    ↓
MainWindow.toggle_theme()
    ├─ Get current theme
    ├─ theme_manager.apply_theme(new_theme)
    ├─ settings.set_theme(new_theme)
    ├─ settings.save()
    └─ Update button text + title styling
    ↓
Entire app redrawn with new theme colors
```

---

## Integration Points for Phase 2+

The following components were read but will be **completely replaced** in Phase 2:

- `src/ui/components/` - Old component library
- `src/ui/main_window.py` - Will be refactored
- `src/ui/file_table.py` - Will use new table implementation
- `src/ui/directory_tree.py` - Will use new sidebar nav
- `src/ui/visualization.py` - Will use new chart system
- `src/ui/themes/` - Will use new CSS-based design tokens

**DO NOT DEPEND ON** these classes for new code — they will be deleted.

**DO DEPEND ON** (stable integration layer):
- ✅ `src/utils/file_utils.py` - File scanning functions (not changing)
- ✅ `src/utils/settings.py` - Settings persistence (not changing)
- ✅ `src/utils/logger.py` - Logging (not changing)
- ✅ `src/models/file_system_model.py` - Table model (may adapt)
- ✅ `src/main.py` - App bootstrap (not changing)

---

## Key Takeaways for Phase 2

1. **File scanning** happens in `ScannerThread` (QThread) and returns `(file_list, total_size, scan_time)`
2. **File list format** is always `list[dict]` with keys: `name`, `path`, `size`, `modified`, `type`
3. **Settings** persisted to `~/.fileanalyzer/settings.json` via `SettingsManager` singleton
4. **Logging** via `FileAnalyzerLogger` singleton (file + console)
5. **Themes** managed via `theme_manager.apply_theme(theme_name)`
6. **Qt Signals** used extensively for UI event handling and cross-component communication
7. **No database** — all file data in memory during session

---

**Audit Complete** ✅
This document forms the integration contract for all subsequent phases.
