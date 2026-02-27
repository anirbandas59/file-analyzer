# File Analyzer — Phase 2 Design System Extraction
**Status**: ✅ COMPLETE
**Date**: 2026-02-27
**Purpose**: Codified design tokens and specifications extracted from `file-analyzer-design-system.html` for PyQt6 implementation.

---

## CSS Custom Properties → PyQt6 Stylesheet Tokens

All design tokens are defined as CSS variables in the HTML. For PyQt6, we'll translate these to stylesheet constants.

### Color Palette — Dark Theme (Default)

**Surfaces**:
```
--surface-bg:          #0d1117   (App background)
--surface-base:        #161b22   (Base surface - panels, cards)
--surface-raised:      #1c2128   (Slightly raised surface)
--surface-overlay:     #212830   (Modal/overlay background)
--surface-hover:       #262e38   (Hover state background)
--surface-active:      #2d3748   (Active/pressed state)
```

**Borders**:
```
--surface-border:      #30363d   (Default border)
--surface-border-subtle: #21262d (Subtle border)
```

**Accent**:
```
--accent-primary:      #00d4ff   (Electric cyan - primary accent)
--accent-primary-dim:  rgba(0, 212, 255, 0.12)   (Accent background 12% opacity)
--accent-primary-glow: rgba(0, 212, 255, 0.25)   (Glow effect 25% opacity)
--accent-primary-dark: #0091b5   (Darker cyan for active states)
```

**Semantic Colors**:
```
--color-success:       #39d353   (Green - success/healthy)
--color-success-dim:   rgba(57, 211, 83, 0.12)
--color-warning:       #f0a500   (Amber - caution/warning)
--color-warning-dim:   rgba(240, 165, 0, 0.12)
--color-danger:        #ff4757   (Red - danger/error)
--color-danger-dim:    rgba(255, 71, 87, 0.12)
--color-info:          #a78bfa   (Purple - info)
--color-info-dim:      rgba(167, 139, 250, 0.12)
--color-orange:        #ff7043   (Orange - secondary)
--color-orange-dim:    rgba(255, 112, 67, 0.12)
```

**Text**:
```
--text-primary:        #e6edf3   (Main text)
--text-secondary:      #7d8590   (Secondary text)
--text-muted:          #484f58   (Muted/disabled text)
--text-link:           #00d4ff   (Links - same as accent)
```

### Color Palette — Light Theme

**Surfaces**:
```
--surface-bg:          #f3f4f6
--surface-base:        #ffffff
--surface-raised:      #f9fafb
--surface-overlay:     #f3f4f6
--surface-hover:       #e5e7eb
--surface-active:      #d1d5db
```

**Borders**:
```
--surface-border:      #e5e7eb
--surface-border-subtle: #f3f4f6
```

**Accent**:
```
--accent-primary:      #0891b2   (Teal - replaces cyan)
--accent-primary-dim:  rgba(8, 145, 178, 0.08)
--accent-primary-glow: rgba(8, 145, 178, 0.15)
```

**Text**:
```
--text-primary:        #111827
--text-secondary:      #4b5563
--text-muted:          #9ca3af
```

### Typography

**Fonts** (from Google Fonts):
```
--font-display:        'Syne', sans-serif     (Headings, bold, modern)
--font-body:           'DM Sans', sans-serif  (Body text, clean)
--font-mono:           'IBM Plex Mono'        (Code, data, monospace)
```

**Sizes**:
```
Base font-size: 14px
Line height: 1.5
-webkit-font-smoothing: antialiased
```

**Predefined Sizes**:
- Display/Title (Page header): 20px, weight 700 (Syne)
- Section Title (Card header): 15px, weight 700 (Syne)
- Body: 14px, weight 400 (DM Sans)
- Label: 13px, weight 500 (DM Sans)
- Small label: 12px, weight 600 (DM Sans)
- Tiny/Caps: 10px, weight 600 uppercase (IBM Plex Mono)
- Monospace: 11-14px (IBM Plex Mono)

### Spacing Scale

```
--sp-1: 4px
--sp-2: 8px
--sp-3: 12px
--sp-4: 16px
--sp-5: 20px
--sp-6: 24px
--sp-8: 32px
--sp-10: 40px
```

**Padding Conventions**:
- Sections/pages: `--sp-5` top/bottom, `--sp-6` left/right (20px / 24px)
- Cards/containers: `--sp-5` padding (20px)
- Buttons/inputs: `--sp-2` vertical, `--sp-4` horizontal (8px / 16px)

### Border Radius

```
--radius-sm:  4px   (Small UI elements, badges)
--radius-md:  8px   (Buttons, inputs, chips)
--radius-lg:  12px  (Cards, containers)
--radius-xl:  16px  (Modals, large containers)
--radius-full: 9999px (Fully rounded - pills, circles)
```

### Shadows

```
--shadow-sm:  0 1px 3px rgba(0,0,0,0.4)    (Small elevation)
--shadow-md:  0 4px 16px rgba(0,0,0,0.5)   (Medium elevation)
--shadow-lg:  0 8px 32px rgba(0,0,0,0.6)   (Large elevation)
--shadow-glow: 0 0 24px rgba(0, 212, 255, 0.2)  (Cyan glow effect)
```

### Transitions

```
--ease-out: cubic-bezier(0.16, 1, 0.3, 1)  (Snappy easing)
--dur-fast: 120ms
--dur-med:  220ms
--dur-slow: 380ms
```

---

## Layout Grid

**App Layout**: 3-row, 2-column CSS Grid

```
┌────────────────────────────────────────────────┐
│          TOPBAR (56px, full width)             │ z-index: 100
├──────────┬──────────────────────────────────────┤
│ SIDEBAR  │                                      │
│ (220px)  │        MAIN CONTENT                  │
│          │     (remaining width)                │
│          │                                      │
├──────────┴──────────────────────────────────────┤
│       STATUSBAR (36px, full width)             │
└────────────────────────────────────────────────┘
```

**CSS Grid Template**:
```css
display: grid;
grid-template-rows: 56px 1fr 36px;        /* topbar | main | statusbar */
grid-template-columns: 220px 1fr;         /* sidebar | content */
grid-template-areas:
  "topbar topbar"
  "sidebar main"
  "statusbar statusbar";
height: 100vh;
```

---

## Component Specifications

### Topbar (56px)
**Location**: Full width, grid area `topbar`
**Background**: `var(--surface-base)` with border-bottom
**Z-index**: 100 (stays on top)
**Shadow**: `var(--shadow-sm)`

**Contents** (flex, left-to-right):
1. **App Logo** (min-width 180px):
   - Icon: 32×32px, gradient (cyan #00d4ff → purple #7c3aed), border-radius 8px, glow shadow
   - Name: "FileAnalyzer", Syne 15px bold, letter-spacing -0.02em

2. **Search Input** (flex: 1, max-width 400px):
   - Background: `--surface-raised`
   - Border: 1px `--surface-border`, rounded full
   - Padding: 8px 16px (with 36px left for icon)
   - Font: 13px, placeholder `--text-muted`
   - Focus: border → `--accent-primary`, box-shadow `--accent-primary-dim`
   - Search icon (left 12px): 14×14px

3. **Right Actions** (flex, gap 12px, margin-left auto):
   - Admin Badge: Amber background, "ADMIN" text
   - Safe Mode Chip: Green background, green checkmark
   - Notification Icon Button: 36×36px icon button
   - Settings Icon Button: 36×36px icon button
   - Theme Toggle: 44×24px pill switch (slides indicator)
   - Scan Button: Primary cyan, glow effect, 36px height

**Button Styles**:
- `.btn-primary`: cyan bg, black text, glow shadow, hover brightness +10%, translateY -1px
- `.btn-icon`: 36×36px, gray border, raised bg, hover lift
- `.theme-toggle`: 44×24px pill, indicator dot slides on theme change

---

### Sidebar (220px)
**Location**: grid area `sidebar`, left edge
**Background**: `--surface-base`
**Border**: 1px right `--surface-border`
**Display**: flex column, overflow hidden
**Padding**: 12px top/bottom, 0 sides

**Sections**:
1. **Navigation Label** (uppercase):
   - Font: 10px bold, 0.08em letter-spacing, `--text-muted`
   - Padding: 16px 20px 8px
   - Text: "NAVIGATION"

2. **Nav Items** (6 total):
   - Padding: 8px 20px
   - Font: 13px, weight 500
   - Border-left: 2px transparent
   - Icons: 18×18px, opacity 70%
   - Badge (optional): red danger color, monospace, top-right
   - `:hover`: bg `--surface-raised`, text → primary
   - `.active`: bg `--accent-primary-dim`, text → cyan, border-left → cyan
   - Content: All Files, Large Files (24 badge), Duplicates (147 badge), Age Analysis, Charts, Export

3. **Divider** (after nav):
   - 1px height, `--surface-border`, margin 12px 20px

4. **Bottom Stats** (margin-top auto):
   - 3 mini stat cards, each:
     - Bg: `--surface-raised`
     - Border: 1px `--surface-border`
     - Border-radius: 8px
     - Padding: 12px
   - Label: 10px uppercase, muted
   - Value: 18px monospace bold, cyan
   - Sub: 11px muted

---

### Main Content Area
**Location**: grid area `main`
**Background**: `--surface-bg`
**Overflow**: scroll-y
**Scrollbar**: 6px wide, `--surface-border` thumb, rounded

---

### Statusbar (36px)
**Location**: grid area `statusbar`, full width
**Background**: `--surface-base`
**Border**: 1px top `--surface-border`
**Font**: 11px monospace, `--text-secondary`
**Display**: flex, gap 20px, padding 0 20px

**Content**:
1. Status indicator: 6×6px pulsing green dot + "Ready" label
2. Separator: `--surface-border` pipe
3. File count (monospace, gray)
4. Separator
5. Total size (monospace, gray)
6. Separator
7. Directory count (monospace, gray)
8. Right side (margin-left auto):
   - "Background indexing" label
   - Progress bar: 120px wide, 3px tall, gradient fill, rounded

---

## Pages & Page Components

### Page Header
**Structure**: Flex row, space-between
**Padding**: 20px 24px
**Border-bottom**: 1px `--surface-border-subtle`

**Title**:
- Font: Syne 20px bold, letter-spacing -0.02em
- Color: `--text-primary`

**Actions** (right side):
- Flex, gap 12px
- Buttons/dropdowns as needed

---

### Stat Cards (Row of 4)
**Grid**: `repeat(4, 1fr)`, gap 16px
**Padding**: 20px 24px (section padding)

**Each Card**:
- Background: `--surface-base`
- Border: 1px `--surface-border`
- Border-radius: 12px
- Padding: 20px
- Top border stripe: 2px (colored by type: cyan/green/orange/red)
- Hover: translateY -2px, shadow-md

**Content**:
1. Icon: 36×36px, rounded 8px, colored bg (dim) + icon color
2. Value: 24px monospace bold (colored)
3. Label: 12px secondary gray
4. Sub: 11px muted, monospace (optional)

**Color Variants**:
- `.cyan::before`: cyan stripe, cyan icon bg, cyan value
- `.green::before`: success stripe, green icon bg, green value
- `.orange::before`: warning stripe, amber icon bg, amber value
- `.red::before`: danger stripe, red icon bg, red value

---

### Toolbar (Filter/View Controls)
**Padding**: 12px 24px
**Border-bottom**: 1px `--surface-border-subtle`
**Display**: flex, gap 12px

**Filter Chips**:
- Flex: 1
- Each chip: 4px vertical, 10px horizontal padding
- Font: 12px, weight 500
- Border: 1px `--surface-border`, rounded full
- Color: `--text-secondary`
- `:hover`: text primary, border muted
- `.active`: bg `--accent-primary-dim`, border cyan, text cyan

**View Switcher** (3 buttons):
- Border: 1px `--surface-border`, rounded 8px
- Each button: 6px vertical, 10px horizontal
- Bg: `--surface-raised`, border-right separator
- `:hover`: text primary, bg hover
- `.active`: text cyan, bg `--accent-primary-dim`

---

### File Table
**Styling**:
- Font: 13px
- Border-collapse: collapse
- Width: 100%

**Header**:
- Font: 11px bold uppercase, letter-spacing 0.06em
- Color: `--text-muted`
- Padding: 12px 16px
- Border-bottom: 1px `--surface-border`
- Sortable: cursor pointer, `:hover` text secondary
- `.sorted`: text → cyan

**Rows**:
- Padding: 12px 16px
- Border-bottom: 1px `--surface-border-subtle`
- Color: `--text-secondary`
- `:hover`: bg `--surface-raised`, text primary
- File name on hover: text → cyan

**Columns**:
1. **Checkbox**: 16×16px, accent-color cyan
2. **Name**:
   - Font: weight 500, primary text
   - Flex: icon (16px) + text
   - Icon types: folder, executable, document, etc.
3. **Size Bar**:
   - Track: 4px height, `--surface-overlay`, rounded full
   - Fill: gradient (cyan → purple), animated
4. **Size**: monospace 12px
5. **Date**: monospace 12px, muted
6. **Type Badge**:
   - Font: monospace 10px bold uppercase
   - Padding: 2px 6px, border-radius 3px
   - Colors by extension:
     - EXE: red bg/text
     - DLL: purple bg/text
     - JPG: green bg/text
     - MP4: cyan bg/text
     - PDF: amber bg/text
     - ZIP: orange bg/text
     - TXT: gray bg/text
7. **Actions**: hidden until row hover, 26×26px buttons (folder/copy/delete)

**Row Actions**:
- Opacity 0, show on `:hover`
- Icons: folder, copy, delete
- Delete button: danger color on hover

---

### Size Visualization Bar (File Type Distribution)
**Container**:
- Bg: `--surface-base`
- Border: 1px `--surface-border`, rounded 12px
- Padding: 16px 20px
- Margin: 0 24px 16px

**Header**: flex space-between
- Label: 12px bold uppercase, muted, letter-spacing 0.06em

**Track**:
- Height: 24px
- Background: `--surface-overlay`
- Border-radius: 8px
- Overflow hidden
- Display: flex

**Segments** (one per file type):
- Colored backgrounds (EXE=red, DLL=purple, etc.)
- Display percentage on segment
- Font: 11px bold white
- Cursor: pointer
- `:hover`: opacity 85%

**Legend**:
- Flex wrap, gap 16px, margin-top 12px
- Each item: dot (8×8px) + label (12px gray)

---

### Duplicate Groups
**Container**:
- Bg: `--surface-base`
- Border: 1px `--surface-border`, rounded 12px
- Margin: 0 24px 16px
- Overflow hidden

**Group Header** (clickable to expand):
- Bg: `--surface-raised`
- Padding: 16px 20px
- Border-bottom: 1px `--surface-border`
- Flex: gap 12px

**Content**:
1. Chevron (expand/collapse)
2. SHA-256 hash: monospace 11px, muted
3. Count badge: red, "2 files" format
4. Savings: monospace 12px bold, success green
5. Delete button (right)

**Duplicate Items** (expandable):
- Padding: 12px 20px
- Border-bottom: 1px `--surface-border-subtle`
- Flex: gap 16px

**Content**:
1. Primary file bg (success 4% opacity)
2. "KEEP" badge (success colors): 10px uppercase
3. Filename (weight 500)
4. Path: monospace 10px muted, truncated
5. Date: monospace 11px muted
6. Size: monospace 12px
7. Delete button

---

### Age Analysis Rows
**Container** (5 rows):
- Bg: `--surface-base`
- Border: 1px `--surface-border`, rounded 12px
- Padding: 16px
- Margin: 0 24px 12px
- Flex: gap 16px

**Indicator Dot**:
- 12×12px circle
- Colors: Recent=green, Active=cyan, Stale=yellow, Archive=orange, Old=red

**Info**:
- Category name: 13px bold
- Description: 12px muted

**Proportion Bar**:
- Width 200px, height 4px
- Gradient fills proportional to count

**Stats** (right):
- Count: monospace 16px bold
- Size: monospace 11px muted

**Hover**: translateX +4px, border-color muted

### Archival CTA Banner
**Background**: gradient (cyan 6% + purple 6%)
**Border**: 1px rgba(cyan, 0.2), rounded 12px
**Padding**: 20px
**Display**: flex, gap 20px

**Left (info)**:
- Title: Syne 15px bold, "Ready to Archive"
- Description: 12px secondary, "Start with oldest files..."

**Right**:
- Button: Primary cyan, "Archive Selected"

---

### Charts Grid (2×2)
**Grid**: `repeat(2, 1fr)`, gap 20px
**Padding**: 20px 24px

**Each Card**:
- Bg: `--surface-base`
- Border: 1px `--surface-border`, rounded 12px
- Padding: 20px

**Header**:
- Flex space-between
- Title: 13px bold muted
- Export icon button (right)

**Chart Area**:
- Height: 200px
- Bg: `--surface-raised`
- Border-radius: 8px
- Placeholder implementations:
  - Pie: conic-gradient sectors
  - Bar: flex bars with labels below
  - Treemap: CSS grid cells

---

### Export Format Cards (3-column)
**Grid**: `repeat(3, 1fr)`, gap 16px
**Padding**: 20px 24px

**Each Card**:
- Bg: `--surface-base`
- Border: 1px `--surface-border`, rounded 12px
- Padding: 24px 20px
- Text-align: center
- Cursor: pointer
- Transition: transform, shadow
- `:hover`: translateY -3px, shadow-md, border → cyan

**Content**:
1. Icon: 48×48px, rounded 12px bg (light dimmed color)
2. Title: Syne 15px bold
3. Description: 12px muted

**Options Below** (section):
- Checkboxes for included data:
  - File metadata
  - Size analysis
  - Age analysis
  - Raw file paths
- Radio buttons for scope:
  - Current directory
  - Selected files only
  - Full scan
- Checkboxes for options:
  - Compress output
  - Include charts PNG
  - Anonymize paths

---

### Large Files
**List Item**:
- Flex: gap 16px
- Padding: 16px 20px
- Border-bottom: 1px `--surface-border-subtle`
- `:hover`: bg `--surface-raised`

**Size Ring** (48×48px):
- SVG circle, rotated -90deg
- Stroke: red (danger), 2-3px width
- Shows percentage fill
- Centered value label

**Info** (flex: 1):
- Filename: 13px bold, weight 500, truncated
- Path: monospace 10px muted, truncated

**Size** (right):
- Monospace 14px bold red
- Text-align right

---

### Modal (Scan Progress)
**Backdrop**:
- Fixed fullscreen
- Background: rgba(0,0,0,0.7)
- Backdrop-filter: blur(4px)
- Z-index: 1000
- Opacity animation on show
- Display: flex center

**Modal**:
- Bg: `--surface-raised`
- Border: 1px `--surface-border`
- Border-radius: 16px
- Padding: 32px
- Width: 440px
- Shadow: lg
- Transform animation: translateY(20px) → 0

**Content**:
1. Title: Syne 18px bold, "Scanning Directory"
2. Description: 13px secondary, "This may take a few moments..."
3. Progress bar: 8px height, gradient fill, animated 0-73%
4. 3 stat boxes (grid): Files Scanned, Processed, Elapsed
   - Each: bg overlay, padding 12px, text-align center
   - Value: monospace 14px cyan bold
   - Label: 10px uppercase muted
5. Current path: monospace 10px muted, truncated

---

### Toast Notifications
**Container**:
- Fixed bottom-right (48px from bottom, 20px from right)
- Z-index: 2000
- Flex column, gap 8px

**Each Toast**:
- Bg: `--surface-raised`
- Border: 1px `--surface-border`, 3px left colored stripe
- Border-radius: 12px
- Padding: 12px 16px
- Shadow: lg
- Min-width: 280px
- Font: 13px
- Animation: slideInToast (translateX 100% → 0, opacity 0 → 1)
- Display: flex, gap 12px

**Variants**:
- `.success`: left border success green, icon success green
- `.warning`: left border amber, icon amber
- `.error`: left border red, icon red

**Icon**: 18×18px, color matches variant

---

## Design System Implementation Notes for PyQt6

1. **Stylesheets**: Use `QMainWindow.setStyleSheet()` with multi-line CSS syntax
2. **Colors**: Convert hex to `QColor()` or use stylesheet color variables
3. **Fonts**: Mapping to system fonts (Syne → OS system serif, DM Sans → OS system sans, IBM Plex Mono → monospace)
4. **Spacing**: Use pixel values directly (PyQt6 doesn't have CSS units)
5. **Borders**: Use `QFrame.setFrameStyle()` or stylesheet `border`
6. **Animations**: Use `QPropertyAnimation` for interactive transitions
7. **Shadows**: Use `QGraphicsDropShadowEffect` for depth effects
8. **Gradients**: Use `QBrush(QLinearGradient)` for colored backgrounds

---

## Theme Toggle Implementation

**Dark Theme** (default):
- All `--surface-*` dark values
- Cyan accent (#00d4ff)
- Light text (#e6edf3)

**Light Theme**:
- All `--surface-*` light values
- Teal accent (#0891b2)
- Dark text (#111827)

**Toggle Mechanism**:
- Store theme name in `settings.theme`
- On toggle: switch stylesheet variables, re-apply stylesheets to all widgets
- Indicator: pill switch with sliding dot (44×24px)

---

## Next Steps: Phase 3

1. Translate all color tokens to PyQt6 `QColor` constants
2. Create stylesheet generator function that swaps dark/light values
3. Build component base classes with these style constants
4. Implement layout grid using `QMainWindow`, `QSplitter`, nested `QWidget` layouts
5. Begin component implementation (buttons, cards, badges, etc.)

---

**Design System Extraction Complete** ✅
Ready for Phase 3 UI rebuild.
