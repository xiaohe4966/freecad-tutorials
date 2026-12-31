# Sketcher 快捷键权威数据（提取自本机 FreeCAD 26.3.0）

> 提取方法：枚举 QAction（objectName 前缀 `Sketcher_`），取真实 text() 和 shortcut()。图标 PNG 由 dump_shortcuts.py 导出到 `icons/`。

## 尺寸约束（标注尺寸）

| 命令 | 快捷键 | 中文名 |
|---|---|---|
| Sketcher_ConstrainDistanceX | L | 水平尺寸 |
| Sketcher_ConstrainDistanceY | I | 垂直尺寸 |
| Sketcher_ConstrainDistance | K, D | 距离尺寸 |
| Sketcher_ConstrainRadiam | K, S | 半径/直径尺寸（圆弧自动判断，推荐） |
| Sketcher_ConstrainRadius | K, R | 半径尺寸 |
| Sketcher_ConstrainDiameter | K, O | 直径尺寸 |
| Sketcher_ConstrainAngle | K, A | 角度尺寸 |
| Sketcher_ConstrainLock | K, L | 锁定位置 |

## 几何约束

| 命令 | 快捷键 | 中文名 |
|---|---|---|
| Sketcher_ConstrainCoincidentUnified | C | 重合约束 |
| Sketcher_ConstrainHorVer | A | 水平/垂直约束（智能） |
| Sketcher_ConstrainHorizontal | H | 水平约束 |
| Sketcher_ConstrainVertical | V | 竖直约束 |
| Sketcher_ConstrainParallel | P | 平行约束 |
| Sketcher_ConstrainPerpendicular | N | 垂直约束（正交） |
| Sketcher_ConstrainTangent | T | 相切/共线约束 |
| Sketcher_ConstrainEqual | E | 相等约束 |
| Sketcher_ConstrainSymmetric | S | 对称约束 |
| Sketcher_ConstrainBlock | K, B | 固定约束 |
| Sketcher_ConstrainSnellsLaw | K, W | 折射约束 |

## 画图工具

| 命令 | 快捷键 | 中文名 |
|---|---|---|
| Sketcher_CreateLine | G, L | 线 |
| Sketcher_CreatePolyline | G, M | 折线 |
| Sketcher_CreatePoint | G, Y | 点 |
| Sketcher_CreateCircle | G, C | 从圆心创建圆 |
| Sketcher_Create3PointCircle | G, 3, C | 三点创建圆 |
| Sketcher_CreateArc | G, A | 从圆心创建圆弧 |
| Sketcher_Create3PointArc | G, 3, A | 三点创建圆弧 |
| Sketcher_CreateRectangle | G, R | 矩形 |
| Sketcher_CreateRectangle_Center | G, V | 居中矩形 |
| Sketcher_CreateOblong | G, O | 圆角矩形 |
| Sketcher_CreateSlot | G, S | 拉槽 |
| Sketcher_CreateArcSlot | G, S, 2 | 弧形槽 |
| Sketcher_CreateRegularPolygon | G, P, R | 多边形 |
| Sketcher_CreateTriangle | G, P, 3 | 三角形 |
| Sketcher_CreateSquare | G, P, 4 | 正方形 |
| Sketcher_CreatePentagon | G, P, 5 | 五边形 |
| Sketcher_CreateHexagon | G, P, 6 | 六边形 |
| Sketcher_CreateFillet | G, F, F | 圆角 |
| Sketcher_CreateChamfer | G, F, C | 倒角 |
| Sketcher_CreateBSpline | G, B, B | 贝塞尔曲线 |
| Sketcher_CreateBSplineByInterpolation | G, B, I | 通过节点创建B样条 |
| Sketcher_CreateEllipseByCenter | G, E, E | 从中心创建椭圆 |
