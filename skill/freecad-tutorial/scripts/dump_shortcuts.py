# -*- coding: utf-8 -*-
# v8: dump Sketcher constraint/geometry tool shortcuts AND icons
import FreeCAD as App
import FreeCADGui as Gui
import time, os, traceback

LOG = "/Users/xiaohem6/WorkBuddy/2026-12-31-15-10-59/freecad_tutorial/flow.log"
ICONDIR = "/Users/xiaohem6/WorkBuddy/2026-12-31-15-10-59/freecad_tutorial/icons"
os.makedirs(ICONDIR, exist_ok=True)

def log(msg):
    with open(LOG, "a") as f:
        f.write("[%s] %s\n" % (time.strftime("%H:%M:%S"), msg))

from PySide6 import QtWidgets, QtCore, QtGui

def wait(sec):
    end = time.time() + sec
    while time.time() < end:
        try:
            QtWidgets.QApplication.processEvents()
        except Exception:
            pass
        time.sleep(0.05)

def run():
    log("=== v8 dump shortcuts+icons ===")
    try:
        wbs = Gui.listWorkbenches()
        key = [k for k in wbs if "sketcher" in k.lower()][0]
        Gui.activateWorkbench(key)
        wait(1.5)
        mw = Gui.getMainWindow()
        seen = set()
        n = 0
        for act in mw.findChildren(QtGui.QAction):
            name = act.objectName()
            if name.startswith("Sketcher_Constrain") or name.startswith("Sketcher_Create"):
                sk = act.shortcut().toString()
                txt = act.text().replace("&", "").replace("\n", " ")
                line = "%s | %s | %s" % (name, sk, txt)
                if line not in seen:
                    seen.add(line)
                    log(line)
                    if name not in seen or True:
                        try:
                            icon = act.icon()
                            if icon and not icon.isNull():
                                pm = icon.pixmap(64, 64)
                                if pm and not pm.isNull():
                                    pm.save(os.path.join(ICONDIR, name + ".png"))
                                    n += 1
                        except Exception:
                            pass
        log("icons saved: %d" % n)
        log("=== v8 DONE ===")
    except Exception:
        log(traceback.format_exc())
    QtCore.QTimer.singleShot(500, QtWidgets.QApplication.instance().quit)

log("=== v8 loaded ===")
QtCore.QTimer.singleShot(6000, run)
