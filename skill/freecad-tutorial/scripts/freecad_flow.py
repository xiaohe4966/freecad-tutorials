# -*- coding: utf-8 -*-
# FreeCAD beginner-flow automation v4
import FreeCAD as App
import FreeCADGui as Gui
import time
import os
import subprocess
import traceback

SHOTS = "/Users/xiaohem6/WorkBuddy/2026-12-31-15-10-59/freecad_shots"
LOG = "/Users/xiaohem6/WorkBuddy/2026-12-31-15-10-59/freecad_tutorial/flow.log"
os.makedirs(SHOTS, exist_ok=True)

def log(msg):
    with open(LOG, "a") as f:
        f.write("[%s] %s\n" % (time.strftime("%H:%M:%S"), msg))

def shot(name):
    p2 = os.path.join(SHOTS, name + ".png")
    subprocess.run(["screencapture", "-x", "-o", "-D", "2", p2], timeout=15)
    if not os.path.exists(p2) or os.path.getsize(p2) < 50000:
        subprocess.run(["screencapture", "-x", "-o", p2], timeout=15)
    log("shot %s size=%s" % (name, os.path.getsize(p2) if os.path.exists(p2) else -1))

try:
    from PySide6 import QtWidgets, QtCore
except ImportError:
    from PySide import QtWidgets, QtCore

def wait(sec):
    end = time.time() + sec
    while time.time() < end:
        try:
            QtWidgets.QApplication.processEvents()
        except Exception:
            pass
        time.sleep(0.05)

def step(name, fn):
    log("STEP begin: " + name)
    try:
        fn()
        log("STEP ok: " + name)
    except Exception:
        log("STEP FAIL: " + name + "\n" + traceback.format_exc())

def fit():
    try:
        Gui.SendMsgToActiveView("ViewFit")
    except Exception:
        pass

def close_modal_later(delay_ms):
    def _close():
        w = QtWidgets.QApplication.activeModalWidget()
        log("modal widget: %s" % w)
        if w is not None:
            try:
                w.accept()
            except Exception:
                try:
                    w.close()
                except Exception:
                    pass
    QtCore.QTimer.singleShot(delay_ms, _close)

def run_flow():
    log("=== flow start ===")
    doc = None
    body = None
    sk = None

    # ---- startup ----
    def s_startup():
        subprocess.run(["osascript", "-e", 'tell application "FreeCAD" to activate'], timeout=10)
        wait(2)
        shot("00_startup")
    step("startup", s_startup)

    # ---- close Start page ----
    def s_close_start():
        mw = Gui.getMainWindow()
        mdi = mw.findChild(QtWidgets.QMdiArea)
        if mdi is None:
            # FreeCAD 1.x tab widget
            for tb in mw.findChildren(QtWidgets.QTabWidget):
                log("tab widget titles: %s" % [tb.tabText(i) for i in range(tb.count())])
        if mdi:
            for sub in list(mdi.subWindowList()):
                t = sub.windowTitle()
                log("sub window: %s" % t)
                if "Start" in t or "开始" in t:
                    sub.close()
        Gui.updateGui()
    step("close_start", s_close_start)

    # ---- workbench (fuzzy match) ----
    def s_workbench():
        for i in range(30):
            wbs = Gui.listWorkbenches()
            keys = [k for k in wbs if "partdesign" in k.lower().replace(" ", "")]
            if keys:
                break
            wait(1)
        wbs = Gui.listWorkbenches()
        log("workbenches: %s" % ",".join(sorted(wbs.keys())))
        keys = [k for k in wbs if "partdesign" in k.lower().replace(" ", "")]
        if keys:
            Gui.activateWorkbench(keys[0])
        Gui.updateGui()
    step("workbench", s_workbench)
    wait(1.5)
    shot("01_partdesign")

    def s_newdoc():
        nonlocal doc
        doc = App.newDocument("Demo")
        App.setActiveDocument("Demo")
        Gui.updateGui()
        fit()
    step("newdoc", s_newdoc)

    def s_body():
        nonlocal body
        body = doc.addObject("PartDesign::Body", "Body")
        doc.recompute()
        Gui.updateGui()
    step("body", s_body)
    wait(1.5)
    shot("02_body")

    # ---- plane selection dialog ----
    def s_plane():
        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(body)
        used = None
        for cmd in ("PartDesign_NewSketch", "Sketcher_NewSketch"):
            try:
                Gui.runCommand(cmd)
                used = cmd
                break
            except Exception as e:
                log("cmd fail %s: %s" % (cmd, e))
        log("plane cmd used: %s" % used)
    step("plane_dialog", s_plane)
    wait(2.0)
    shot("03_plane_select")

    def s_close_dialog():
        Gui.Control.closeDialog()
    step("close_dialog", s_close_dialog)

    # ---- sketch + rectangle ----
    def s_sketch():
        nonlocal sk
        try:
            sk = body.newObject("Sketcher::SketchObject", "Sketch")
        except Exception:
            sk = doc.addObject("Sketcher::SketchObject", "Sketch")
        try:
            xy = [f for f in body.Origin.OriginFeatures if "XY" in f.Name][0]
            try:
                sk.AttachmentSupport = [(xy, "")]
            except Exception:
                sk.Support = [(xy, "")]
            sk.MapMode = "FlatFace"
        except Exception as e:
            log("attach fail: " + str(e))
        doc.recompute()
    step("sketch_create", s_sketch)

    def s_draw():
        import Part
        V = App.Vector
        sk.addGeometry(Part.LineSegment(V(0, 0, 0), V(60, 0, 0)), False)
        sk.addGeometry(Part.LineSegment(V(60, 0, 0), V(60, 40, 0)), False)
        sk.addGeometry(Part.LineSegment(V(60, 40, 0), V(0, 40, 0)), False)
        sk.addGeometry(Part.LineSegment(V(0, 40, 0), V(0, 0, 0)), False)
        doc.recompute()
    step("draw", s_draw)

    def s_edit():
        Gui.ActiveDocument.setEdit(sk.Name)
        wait(0.8)
        fit()
    step("sketch_edit", s_edit)
    wait(2.0)
    shot("04_sketch_rect")

    def s_constrain():
        import Sketcher
        sk.addConstraint(Sketcher.Constraint("Coincident", 0, 2, 1, 1))
        sk.addConstraint(Sketcher.Constraint("Coincident", 1, 2, 2, 1))
        sk.addConstraint(Sketcher.Constraint("Coincident", 2, 2, 3, 1))
        sk.addConstraint(Sketcher.Constraint("Coincident", 3, 2, 0, 1))
        sk.addConstraint(Sketcher.Constraint("Horizontal", 0))
        sk.addConstraint(Sketcher.Constraint("Horizontal", 2))
        sk.addConstraint(Sketcher.Constraint("Vertical", 1))
        sk.addConstraint(Sketcher.Constraint("Vertical", 3))
        sk.addConstraint(Sketcher.Constraint("DistanceX", 0, 1, 0, 2, 60.0))
        sk.addConstraint(Sketcher.Constraint("DistanceY", 1, 1, 1, 2, 40.0))
        sk.addConstraint(Sketcher.Constraint("Coincident", 0, 1, -1, 1))
        doc.recompute()
        fit()
    step("constrain", s_constrain)
    wait(1.5)
    shot("05_sketch_constrained")

    def s_close_edit():
        Gui.ActiveDocument.resetEdit()
    step("close_edit", s_close_edit)

    def s_hide():
        sk.ViewObject.Visibility = False
        Gui.updateGui()
    step("hide_sketch", s_hide)

    # ---- Pad dialog ----
    def s_pad_dialog():
        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(sk)
        Gui.runCommand("PartDesign_Pad")
    step("pad_dialog", s_pad_dialog)
    wait(2.0)
    shot("06_pad_dialog")

    def s_close_pad():
        Gui.Control.closeDialog()
    step("close_pad", s_close_pad)

    def s_pad_make():
        try:
            pad = body.newObject("PartDesign::Pad", "Pad")
            pad.Profile = sk
            pad.Length = 20.0
            doc.recompute()
        except Exception:
            log(traceback.format_exc())
    step("pad_make", s_pad_make)

    def s_iso():
        Gui.activeDocument().activeView().viewIsometric()
        fit()
    step("iso", s_iso)
    wait(1.5)
    shot("07_solid_done")

    # ---- error demo: sketch outside body ----
    def s_outside():
        import Part
        sk2 = doc.addObject("Sketcher::SketchObject", "Sketch_Outside")
        sk2.addGeometry(Part.Circle(App.Vector(0, 0, 0), App.Vector(0, 0, 1), 15.0), False)
        doc.recompute()
        sk2.ViewObject.Visibility = True
    step("sketch_outside", s_outside)

    def s_select_outside():
        sk2 = doc.getObject("Sketch_Outside")
        Gui.Selection.clearSelection()
        Gui.Selection.addSelection(sk2)
    step("select_outside", s_select_outside)
    wait(1.0)
    shot("08_sketch_outside_body")

    # modal error dialog: schedule shot DURING modal loop, close after
    def _snap09():
        shot("09_pad_error_dialog")
    QtCore.QTimer.singleShot(1200, _snap09)
    close_modal_later(2600)
    def s_pad_error():
        Gui.runCommand("PartDesign_Pad")
    step("pad_error_trigger", s_pad_error)
    wait(3.0)

    # ---- final clean state ----
    def s_final():
        sk2 = doc.getObject("Sketch_Outside")
        if sk2:
            sk2.ViewObject.Visibility = False
        Gui.Selection.clearSelection()
        Gui.updateGui()
    step("final", s_final)
    shot("10_final")

    log("=== ALL_DONE ===")
    QtCore.QTimer.singleShot(1500, QtWidgets.QApplication.instance().quit)

log("=== script loaded, scheduling flow ===")
QtCore.QTimer.singleShot(6000, run_flow)
