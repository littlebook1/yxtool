# 弈星工具 (yixing_tool) 工程重构计划 v2

## 项目概述

PyQt5 桌面应用，用于讯飞多语种 NLU 数据处理（标注/清洗/翻译路线验证）。
支持 14 种语言，8 个功能 Tab + 皮肤/音乐模块。

## 目标工程结构

```
yixing_tool/
├── main.py              # 入口：仅启动 QApplication + 显示主窗口
├── ui/                  # UI 层
│   ├── __init__.py
│   ├── main_window.py   # YXWindow（原 main.py 主类）
│   ├── trans_dialog.py  # TransDlg（原 trans.py）
│   ├── chat_dialog.py   # ChatDlg（原 chat.py）
│   └── generated/       # Qt Designer / pyrcc5 自动生成，不手动修改
│       ├── __init__.py
│       ├── augtool_ui.py    # 原 augtool.py
│       ├── transdlg_ui.py   # 原 transdlg.py
│       ├── chatdlg_ui.py    # 原 chatdlg.py
│       └── images_rc.py     # 原 images_rc.py
├── core/                # 业务逻辑层（无 UI 依赖）
│   ├── __init__.py
│   ├── xlsx_converter.py    # 原 pageXlsx2Txt.py
│   ├── data_cleaner.py      # 原 pageCleanData.py
│   ├── emoji_checker.py     # 原 pageCleanEmoji.py
│   ├── sentence_augmentor.py # 原 pageAddSen.py
│   ├── reply_generator.py   # 原 pageReply.py
│   ├── trans_validator.py   # 原 pageTransDlg.py
│   ├── nlu_mapper.py        # 原 pageTransRoute.py 的映射函数
│   └── help_text.py         # 原 pageHelp.py
├── api/                 # 外部 API 封装
│   ├── __init__.py
│   ├── config.py        # API Key/URL 配置（从 pageTransRoute.py 提取）
│   ├── xunfei_trans.py  # 讯飞翻译 HTTP 调用（原 trans() 函数）
│   └── xunfei_nlu.py    # 讯飞 NLU/回复语 API（原 getCnNlu/getCnReply）
├── state/               # 状态管理
│   ├── __init__.py      # 向后兼容再导出
│   ├── skill_config.py  # skillState（技能协议配置，只读）
│   └── app_state.py     # 运行时可变状态
├── resources/           # 非代码资源
│   ├── images.qrc
│   ├── yxlogo.ico
│   └── source/          # .ui 源文件备份
│       ├── augtool.ui
│       ├── transdlg.ui
│       └── chatdlg.ui
└── data/
    └── mult.json        # 翻译缓存（不纳入版本控制）
```

## 敏感数据清理（Phase A）

已删除/待删除的数据文件：
- `错误数据/` 全目录（NLU 语料、映射表、测试数据）
- `data/数据集/` 全目录（训练集/测试集 xlsx/txt）
- `闲聊/` 全目录（闲聊语料）
- `原始数据/` 全目录（原始笑话语料）

保留：`data/mult.json`（翻译缓存，运行时必需），`.gitignore` 已排除

## 重构步骤

### Phase A: 删除敏感数据 ✅（已执行 result*.xlsx）
- [ ] 删除 错误数据/ 全目录
- [ ] 删除 data/数据集/ 全目录
- [ ] 删除 闲聊/ 全目录
- [ ] 删除 原始数据/ 全目录

### Phase B: 建立目录结构
- [ ] mkdir ui/ ui/generated/ core/ api/ state/ resources/source/

### Phase C: 迁移 UI 层文件
- [ ] augtool.py → ui/generated/augtool_ui.py
- [ ] transdlg.py → ui/generated/transdlg_ui.py
- [ ] chatdlg.py → ui/generated/chatdlg_ui.py
- [ ] images_rc.py → ui/generated/images_rc.py
- [ ] trans.py → ui/trans_dialog.py（更新 import）
- [ ] chat.py → ui/chat_dialog.py（更新 import）
- [ ] *.ui 文件 → resources/source/

### Phase D: 拆分 state.py
- [ ] skillState → state/skill_config.py
- [ ] 其余状态类 → state/app_state.py
- [ ] state/__init__.py 做向后兼容再导出

### Phase E: 迁移 core/ 模块
- [ ] pageXlsx2Txt.py → core/xlsx_converter.py
- [ ] pageCleanData.py → core/data_cleaner.py
- [ ] pageCleanEmoji.py → core/emoji_checker.py
- [ ] pageAddSen.py → core/sentence_augmentor.py
- [ ] pageReply.py → core/reply_generator.py
- [ ] pageTransDlg.py → core/trans_validator.py
- [ ] pageHelp.py → core/help_text.py
- [ ] 删除 pageSkillChange.py（全注释死代码）

### Phase F: 拆分 api/ 模块
- [ ] pageTransRoute.py → api/config.py + api/xunfei_trans.py + api/xunfei_nlu.py + core/nlu_mapper.py

### Phase G: 重构 main.py
- [ ] YXWindow → ui/main_window.py（更新所有 import）
- [ ] main.py 精简为纯启动入口

### Phase H: 编写 README.md

### Phase I: Git 提交

## 注意事项

- `ctypes.windll` 是 Windows 专属，迁移时用 try/except 保护
- `mult.json` 路径改为 `Path(__file__).parent.parent / 'data' / 'mult.json'`
- `source.zip` 的 `resource_path()` 方法保留不变（PyInstaller 兼容）
- Qt 资源 `images_rc` 必须在 `QApplication` 创建后、任何 `QPixmap` 之前 import
