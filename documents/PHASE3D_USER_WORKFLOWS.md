# Phase 3d: User Workflows & File Operations

## Overview
Phase 3d implements actual user interactions and file operations across the application. While Phase 3c wired backend data to UI, Phase 3d makes the app *functional* - users can perform real actions.

**Status**: Planning → In Progress
**Scope**: 8 core workflows across 4 pages
**Estimated**: 1-2 sessions

---

## 1. DuplicatesPage: Duplicate Deletion Workflow

### Current State
✅ UI complete: Groups, file lists, checkboxes, "Select All" buttons
❌ No delete functionality

### Requirements
1. **Selection Management**
   - Track which files are selected across groups
   - "Select All" button selects all files in that group
   - Visual feedback on selected items (highlight)
   - Auto-select strategy: Keep 1 copy, select rest for deletion

2. **Batch Deletion**
   - "Delete Selected" button (primary red styling)
   - Confirmation dialog showing:
     - Number of files to delete
     - Total space to free
     - List of files
   - Safe deletion: Move to system Recycle Bin (not permanent delete)
   - Progress indicator during deletion
   - Success toast notification with space freed

3. **Error Handling**
   - Permission denied → Show warning, skip file, continue
   - File locked → Show toast, offer retry later
   - Partial failure → Show summary of deleted vs. failed

### Implementation Steps
- [ ] Add selection state tracking to DuplicatesPage
- [ ] Implement "Select All" button behavior
- [ ] Create delete confirmation dialog
- [ ] Wire up delete operations (use os.remove or send2trash)
- [ ] Add toast notifications for feedback
- [ ] Add progress indicator
- [ ] Test with real duplicate files

---

## 2. AgeAnalysisPage: Archive Workflow

### Current State
✅ UI complete: 5 age categories, file lists
❌ No archive/delete functionality

### Requirements
1. **Archive Operations** (Move old files to archive location)
   - Target category: ARCHIVE (180-365 days) and OLD (> 1 year)
   - Archive button per category
   - Select files → Choose archive destination → Move

2. **Smart Selection**
   - Pre-select files in ARCHIVE and OLD categories
   - Show total size of selected files
   - Allow deselection before archiving

3. **Archive Workflow**
   - File dialog to select destination folder
   - Move files (not copy) to destination
   - Progress indicator
   - Success notification showing count + size moved
   - Update UI to remove archived files from lists

4. **View Controls**
   - Expand/collapse file lists per category
   - Show/hide individual files
   - Sorting options (by date, size, name)

### Implementation Steps
- [ ] Add state tracking for category expansion
- [ ] Implement file selection per category
- [ ] Create archive dialog with destination picker
- [ ] Wire up file move operations
- [ ] Add progress tracking
- [ ] Add toast notifications
- [ ] Test with various file ages

---

## 3. LargeFilesPage: Threshold & Bulk Operations

### Current State
✅ UI complete: Slider, threshold spinner, file list
❌ No delete/move operations

### Requirements
1. **Threshold Filtering**
   - Slider updates file list in real-time
   - Spinbox shows/syncs with slider value
   - Display count of files matching threshold
   - Show total space consumed

2. **Bulk Operations**
   - Checkbox selection on file list
   - "Select All Files" button (selects all matching threshold)
   - "Delete Selected" button
   - "Move to Archive" button (like AgeAnalysisPage)
   - Show space savings preview

3. **Confirmation & Safety**
   - Show what will happen before action
   - Option to preview files
   - Confirmation dialog
   - Undo possibility (via toast notification)

### Implementation Steps
- [ ] Wire slider to file filtering
- [ ] Implement real-time count/size updates
- [ ] Add selection state tracking
- [ ] Create bulk delete workflow
- [ ] Create bulk archive workflow
- [ ] Add error handling for large files
- [ ] Test with various file sizes

---

## 4. FilesPage: Quick Actions & Smart Filtering

### Current State
✅ UI complete: Stat cards, filter chips, file table
❌ Limited filtering, no row actions

### Requirements
1. **Smart Filter Chips**
   - "All Types" → Show all files
   - "Documents" → Filter by extensions (.pdf, .doc, .xls, etc.)
   - "Media" → Filter by extensions (.mp4, .jpg, .png, etc.)
   - "Archives" → Filter by extensions (.zip, .rar, .7z, etc.)
   - "System" → Filter by extensions (.exe, .dll, .sys, etc.)
   - Only 1 chip active at a time (radio button style)

2. **File Table Actions**
   - Delete individual file
   - Open in explorer
   - Copy path to clipboard
   - Right-click context menu
   - Keyboard shortcuts (Delete key)

3. **Search Integration**
   - TopBar search field filters files by name
   - Real-time search results
   - Search + filter combination

4. **Statistics Auto-Update**
   - Stat cards update based on filters/search
   - Show filtered file count
   - Show filtered total size
   - Show filtered directory count

### Implementation Steps
- [ ] Implement filter chip selection logic
- [ ] Create file type filter mappings
- [ ] Update file table based on filter
- [ ] Implement row action handlers (delete, open, copy path)
- [ ] Create context menu
- [ ] Wire up search bar from TopBar
- [ ] Auto-update stat cards on filter change
- [ ] Add keyboard shortcuts
- [ ] Test search + filter combinations

---

## 5. ChartsPage: Interactive Visualizations

### Current State
✅ UI complete: 4 chart placeholders
❌ Actual matplotlib charts not rendered

### Requirements
1. **Real Chart Rendering**
   - Replace placeholder containers with actual QMatplotlibCanvas widgets
   - Pie chart: File type distribution
   - Bar chart: Storage by file type
   - Treemap: File size treemap
   - Line chart: Age distribution timeline

2. **Interactivity**
   - Hover tooltips showing values
   - Click segments to drill down
   - Export chart as image
   - Responsive resizing

3. **Data Binding**
   - Charts auto-update when files change
   - Charts reflect current filter/search state
   - Theme colors applied to charts

### Implementation Steps
- [ ] Create matplotlib canvas wrapper for PyQt6
- [ ] Implement pie chart (file types)
- [ ] Implement bar chart (storage by type)
- [ ] Implement treemap (file sizes)
- [ ] Implement line chart (age distribution)
- [ ] Add hover tooltips
- [ ] Add chart export
- [ ] Connect to AppState signals
- [ ] Test with various datasets

---

## 6. ExportPage: Export Operations

### Current State
✅ UI complete: 3 format cards, export options, export button
❌ Actual export logic not wired up

### Requirements
1. **Export Format Handlers**
   - CSV: Standard comma-separated format
   - JSON: Structured hierarchical format
   - HTML: Styled, self-contained report
   - Optional: Excel (.xlsx)

2. **Export Options**
   - Include file hashes (SHA-256)
   - Include file paths
   - Include timestamps
   - Include MIME types
   - Filter to apply (current filter state)
   - Custom filename

3. **Export Workflow**
   - Select format (radio button)
   - Select options (checkboxes)
   - File dialog to choose destination
   - Progress indicator during export
   - Success notification with file size + location
   - Open file/folder after export

4. **Data Accuracy**
   - Export includes all selected files
   - Formatting is readable
   - File paths are preserved
   - Unicode/special characters handled

### Implementation Steps
- [ ] Implement CSV export formatter
- [ ] Implement JSON export formatter
- [ ] Implement HTML export formatter
- [ ] Connect format selection to export button
- [ ] Create file dialog for destination
- [ ] Wire up export button action
- [ ] Add progress tracking
- [ ] Add toast notifications
- [ ] Test all 3 formats with sample data
- [ ] Verify exported files are valid

---

## 7. SettingsDialog: Persistence & Preferences

### Current State
⚠️ Settings dialog exists but unclear if fully wired to AppState

### Requirements
1. **Settings Categories**
   - Appearance: Theme (light/dark), default view (list/grid/details)
   - Behavior: Auto-scan on startup, confirmation dialogs, delete mode
   - Performance: Virtual scrolling enabled, thumbnail caching, indexing

2. **Persistence**
   - Save settings to ~/.fileanalyzer/settings.json
   - Load settings on app startup
   - Apply settings immediately

3. **Reset Functionality**
   - "Reset to Defaults" button
   - Confirmation dialog
   - Reload app or just reset values

### Implementation Steps
- [ ] Create SettingsModel dataclass
- [ ] Implement save/load from JSON
- [ ] Wire SettingsDialog to save on close
- [ ] Apply settings on startup
- [ ] Test theme persistence across sessions
- [ ] Test behavior settings persistence

---

## 8. TopBar: Search & Scan Integration

### Current State
✅ UI complete: Search pill, buttons
⚠️ Scan button wired, search not integrated

### Requirements
1. **Search Bar**
   - Real-time file name search
   - Case-insensitive matching
   - Updates FilesPage results
   - Shows match count
   - Clear button (X icon)

2. **Scan Button Integration**
   - Click → File dialog to select directory
   - Disable UI during scan
   - Show progress in statusbar
   - Cancel button if long scan
   - Auto-update all pages on completion

3. **Admin Badge & Safe Mode**
   - Show admin badge if app running as admin
   - Safe mode toggle (prevents accidental deletion)
   - Visual indication (highlight/color change)

### Implementation Steps
- [ ] Wire search bar to file filtering
- [ ] Update FilesPage on search changes
- [ ] Show match count in search pill
- [ ] Connect scan button to full workflow
- [ ] Disable interactions during scan
- [ ] Add admin detection
- [ ] Implement safe mode logic
- [ ] Test search + scan combined

---

## Data Flow Architecture

```
┌─────────────────────────────────────────────────┐
│         User Action (Delete, Archive, etc)       │
└──────────────────┬──────────────────────────────┘
                   ↓
        ┌─────────────────────────┐
        │  Confirmation Dialog     │
        │ (Show what will happen)  │
        └────────────┬────────────┘
                     ↓
        ┌─────────────────────────┐
        │  File Operation         │
        │ (Delete/Move/Export)    │
        └────────────┬────────────┘
                     ↓
        ┌─────────────────────────┐
        │  Progress Indicator     │
        │ (Show status)           │
        └────────────┬────────────┘
                     ↓
        ┌─────────────────────────┐
        │  Toast Notification     │
        │ (Success/Error)         │
        └────────────┬────────────┘
                     ↓
        ┌─────────────────────────┐
        │  Update AppState        │
        │ (Refresh file list)     │
        └────────────┬────────────┘
                     ↓
        ┌─────────────────────────┐
        │  UI Auto-Updates        │
        │ (All pages refresh)     │
        └─────────────────────────┘
```

---

## Success Criteria

### Functionality
- [ ] Delete duplicate files with confirmation
- [ ] Archive old files to custom location
- [ ] Filter files by type (documents, media, archives, system)
- [ ] Search files by name
- [ ] Export in CSV, JSON, HTML formats
- [ ] Charts render with real data
- [ ] Settings persist across sessions

### User Experience
- [ ] No data loss (confirmation dialogs always shown)
- [ ] Progress feedback during long operations
- [ ] Success/error notifications on completion
- [ ] Keyboard shortcuts work (Delete key, Ctrl+A, etc.)
- [ ] Mobile-friendly touch targets (checkbox 24px+)

### Error Handling
- [ ] Permission errors handled gracefully
- [ ] Locked files skipped with notification
- [ ] Partial operations complete with summary
- [ ] Export handles Unicode/special characters
- [ ] Search handles empty results

### Performance
- [ ] Delete operations complete in < 5 seconds for 100 files
- [ ] Search filters results in < 500ms
- [ ] Charts render in < 1 second
- [ ] No UI freezing during operations

---

## Implementation Order

1. **Week 1: Core Operations**
   - [ ] DuplicatesPage delete workflow (highest value)
   - [ ] AgeAnalysisPage archive workflow
   - [ ] Error handling patterns

2. **Week 2: Enhanced Features**
   - [ ] FilesPage filtering & search
   - [ ] LargeFilesPage bulk operations
   - [ ] SettingsDialog persistence

3. **Week 3: Polish**
   - [ ] ChartsPage real visualizations
   - [ ] ExportPage all formats
   - [ ] TopBar search integration

4. **Week 4: Testing & Optimization**
   - [ ] Comprehensive testing
   - [ ] Performance optimization
   - [ ] User acceptance testing

---

## Notes
- All file operations should use `os.remove()` for permanent delete or `send2trash` for safe deletion
- All dialogs should block user input until resolved
- All async operations should show progress indicators
- All user actions should be logged for debugging
- Error messages should be user-friendly, not technical
