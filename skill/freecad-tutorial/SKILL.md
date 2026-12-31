---
name: freecad-tutorial
description: This skill should be used when the user asks to create FreeCAD tutorials with real screenshots (e.g. "写一个 FreeCAD 教程", "FreeCAD 新手教程", "帮我截 FreeCAD 界面图", "FreeCAD 报错怎么回事", "生成 FreeCAD 教程并上传 GitHub"), or needs to drive the FreeCAD GUI programmatically on this Mac, annotate screenshots with arrows/rings, or answer beginner questions about the Sketcher↔PartDesign workflow. It bundles verified GUI-automation scripts, environment facts, a beginner-pitfalls knowledge base, a shortcut database, and an HTML tutorial template.
agent_created: true
---

# FreeCAD Tutorial Builder

Generate FreeCAD tutorials backed by **real screenshots captured from the user's own FreeCAD**, answer beginner questions with verified facts, and publish to the open-source GitHub repo.

## Environment facts (verified on this machine)

- FreeCAD 26.3.0 at `/Applications/FreeCAD.app` (binary: `Contents/MacOS/FreeCAD`)
- macOS, dual display; FreeCAD restores onto **display 2**; capture it with `screencapture -x -o -D 2`
- User is a Chinese-speaking beginner; tutorial text and UI names use Simplified Chinese

## Workflow for generating a new tutorial

1. Read `references/automation-lessons.md` **before** writing any FreeCAD automation script — it lists all verified pitfalls (script timing, workbench names, modal dialogs, screen capture).
2. Read `references/pitfalls.md` to pick accurate beginner content and real error messages.
3. Reuse `scripts/freecad_flow.py` as the automation skeleton: it performs the standard beginner flow (switch workbench → create Body → plane selection dialog → sketch → constraints → Pad → reproduce the "sketch outside Body" error) and takes screenshots at each step. Modify/extend the step functions for the new tutorial topic.
4. Run it in background: `/Applications/FreeCAD.app/Contents/MacOS/FreeCAD <script.py>`; monitor progress by tailing the script's log file (stdout is buffered until exit).
5. Annotate screenshots with `scripts/annotate.py` (red rings + numbered yellow badges; badge placement auto-avoids toolbar rows). Define per-image coordinates in 1080-view space; actual screenshots are 2560×1440 (scale = width/1080).
6. Build the tutorial HTML from `assets/tutorial-template.html`: self-contained, dark theme, adaptive width (no max-width), all screenshots **embedded as base64 JPEG** (downscale to 1600px width, quality ~87) because the WorkBuddy preview panel cannot load relative image paths.
7. Use `scripts/dump_shortcuts.py` to extract authoritative tool names + shortcuts + icons from the user's FreeCAD (never guess shortcuts; versions differ).
8. Present the HTML with `present_files` and verify rendering if possible.

## Answering beginner questions

- Consult `references/pitfalls.md` (common errors + fixes) and `references/shortcuts.md` (verified shortcut database for this machine's version).
- When the user posts a screenshot, inspect it directly (toolbar row, task panel, status bar) and explain each indicator (under-constraint warning, red ✗ status message, constraint list icons).

## Publishing to GitHub

- Repo: `xiaohe4966/freecad-tutorials` (open source, MIT). Structure: `tutorials/` (self-contained HTML), `docs/` (pitfalls guide), `skill/` (this skill folder copy), `README.md` index of tutorials.
- After generating a new tutorial: copy the HTML into `tutorials/`, update `README.md` index, commit with a concise message, push via `gh`.
- Commit only what is public-safe; never include personal paths or secrets in repo files (rewrite output dirs as relative paths).

## Key constraints

- Never call `osascript 'tell application "FreeCAD" to activate'` — it spawns a second instance that covers the working window. Use Qt `showMaximized()/raise_()/activateWindow()` from inside the FreeCAD script instead.
- Scripts passed on the FreeCAD command line run too early: wrap the whole flow in `QtCore.QTimer.singleShot(6000, run_flow)` and use a `wait()` helper that spins `QApplication.processEvents()`.
- Modal error dialogs block the script thread: pre-schedule screenshot + `activeModalWidget().accept()` via `QTimer.singleShot` before triggering the error.
- Log every step to a file with immediate flush; stdout from FreeCAD is invisible until the process exits.
