# FreeCAD GUI 自动化踩坑实录（本机已验证）

本机环境：FreeCAD 26.3.0（Git shallow, Libs 26.3.0R20261203），macOS，双显示器（FreeCAD 停留在显示器 2），WorkBuddy 在主屏。

## 1. 脚本执行时机（最重要）

`/Applications/FreeCAD.app/Contents/MacOS/FreeCAD script.py` 传入的脚本**在 GUI 完全就绪之前执行**：

- 工作台列表未加载 → `Gui.activateWorkbench("PartDesign")` 报 `KeyError: No such workbench`，且异常后脚本静默终止（stdout 被 buffer，看不到任何输出）
- **必须**用 `QtCore.QTimer.singleShot(6000, run_flow)` 延迟执行整个流程，等事件循环跑起来、工作台注册完成
- 脚本内的 `time.sleep()` 会阻塞 Qt 事件循环，QTimer 不触发 —— 必须用 `processEvents()` 轮询式等待：
  ```python
  def wait(sec):
      end = time.time() + sec
      while time.time() < end:
          QtWidgets.QApplication.processEvents()
          time.sleep(0.05)
  ```

## 2. 工作台注册名

- 本版本是 `PartDesignWorkbench` / `SketcherWorkbench`（不是 `PartDesign`/`Sketcher`）
- 用模糊匹配最稳：
  ```python
  keys = [k for k in Gui.listWorkbenches() if "partdesign" in k.lower().replace(" ", "")]
  Gui.activateWorkbench(keys[0])
  ```

## 3. 双实例问题（用户可见的坑）

- ❌ 禁止 `osascript -e 'tell application "FreeCAD" to activate'`：LaunchServices 会**再拉起一个新实例**，盖住脚本正在操作的那个窗口（用户会看到两个 FreeCAD）
- ✅ 改用进程内 API：
  ```python
  mw = Gui.getMainWindow()
  mw.showMaximized(); mw.raise_(); mw.activateWindow()
  ```
- 启动前先 `pkill -x freecad` 清残留进程

## 4. 截屏

- 显示器 2：`screencapture -x -o -D 2 out.png`（不加 `-D` 只截主屏，FreeCAD 不在那）
- 实际分辨率 2560×1440；标注脚本用 1080 逻辑坐标时 scale = 2560/1080 ≈ 2.37
- 先截后关：截图动作要有足够 wait（1.5–2s），让界面刷新完成

## 5. 模态弹窗会卡死脚本

- `Gui.runCommand("PartDesign_Pad")` 对非法选择弹出**模态** QMessageBox，`runCommand` 在弹窗关闭前不返回，脚本后续代码全部不执行
- 解法：触发前用 QTimer 预排「截图」和「自动关闭」：
  ```python
  QtCore.QTimer.singleShot(1200, lambda: shot("09_pad_error_dialog"))
  def _close():
      w = QtWidgets.QApplication.activeModalWidget()
      if w: w.accept()
  QtCore.QTimer.singleShot(2600, _close)
  Gui.runCommand("PartDesign_Pad")   # 弹窗期间 timer 在模态事件循环里照常触发
  ```

## 6. 开始页（Start page）

- 没有任何文档时关闭开始页，FreeCAD 会**自动重新打开**
- 正确顺序：先 `App.newDocument()` 再关开始页：
  ```python
  mdi = Gui.getMainWindow().findChild(QtWidgets.QMdiArea)
  for sub in mdi.subWindowList():
      if "Start" in sub.windowTitle() or "开始" in sub.windowTitle():
          sub.close()
  ```
- 新建文档后调 `Gui.SendMsgToActiveView("ViewFit")`，否则图形小到看不见

## 7. 权威快捷键/图标提取

- 快捷键**不要凭记忆写**，版本间差异大（本版本 `L`=水平尺寸、`K,S`=半径/直径，与旧版完全不同）
- 枚举 `Gui.getMainWindow().findChildren(QtGui.QAction)`（PySide6 中 QAction 在 **QtGui** 不是 QtWidgets），过滤 objectName 前缀 `Sketcher_`，取 `.text()` / `.shortcut().toString()` / `.icon().pixmap(64,64)` 保存 PNG
- 结果存 `references/shortcuts.md`

## 8. 日志与调试

- FreeCAD 的 stdout 在进程退出前不可见（pipe buffer），**所有进度必须写日志文件并即时 flush**
- 每一步用 try/except + traceback 包住（step 函数模式），失败继续跑后面步骤
- 判断脚本是否卡住：看日志最后一行停在哪个 STEP，或 `pgrep -fl freecad`

## 9. HTML 教程成品

- WorkBuddy 预览面板通过内置静态服务器打开 HTML，**相对路径图片全部 404** → 必须内嵌 base64
- 内嵌做法：PIL 缩到 1600px 宽 → JPEG q87 → `data:image/jpeg;base64,...`（10 张约 1.3MB）
- 用户偏好：深色主题、宽度自适应（不设 max-width）、点击图片新标签页看原图、中文
- 标注风格：红圈 + 黄底黑字数字徽章；徽章避开工具栏行（环心 y < 90 视觉像素时放环下方）；坐标写 1080 逻辑宽度空间
