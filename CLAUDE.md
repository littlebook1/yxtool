# 弈星工具 (ui-yixing3.0) 工程重构计划

## 项目概述

PyQt5 桌面应用，用于讯飞多语种 NLU 数据处理（标注/清洗/翻译路线验证）。
支持 14 种语言，8 个功能 Tab + 皮肤/音乐模块。

## 技术栈

- Python 3.x + PyQt5
- pandas（xlsx 读写）
- pygame（音乐播放）
- 讯飞 NLU/翻译 API

## 发现的问题

### 死代码
- `state.py` 第 268-300 行：注释掉的 QMediaPlayer/QMediaPlaylist 初始化代码（已被 pygame 替代）
- `main.py` 中多处注释掉的 QMediaPlayer 相关代码块

### 重复逻辑
- `main.py` 中 14 个 `langSelectXX` 方法（EN/JA/RU/FR/ES/AR/KO/DE/TH/IT/VI/PT/HI/CN）逻辑完全相同，只有语言代码不同
- `state.py` 中 `cleanTagState.mSkillDict` 和 `skillState.mSkillDict` 的技能/槽位定义高度重复（维护两份相同结构）

### 崩溃风险
- `state.py` 第 156-157 行：`transDlg` 类在模块加载时直接读取 `mult.json`，文件不存在时直接崩溃

### 架构问题
- `main.py` 超过 2100 行，`YXWindow` 类包含所有业务逻辑，无分层

## 重构计划

### Phase 1: 清除死代码
- [ ] 删除 `state.py` 第 268-300 行注释掉的 QMediaPlayer 代码块
- [ ] 删除 `main.py` 中注释掉的 QMediaPlayer 相关代码

### Phase 2: 修复崩溃风险
- [ ] 将 `transDlg.multDict` 从类定义时加载改为懒加载（方法调用时加载）

### Phase 3: 合并重复语言选择方法
- [ ] 将 14 个 `langSelectXX` 方法合并为 `langSelect(lang: str)` 一个方法
- [ ] 用 `lambda` 更新所有按钮的 `clicked.connect` 绑定

### Phase 4: 合并重复 skillDict
- [ ] 将 `cleanTagState.mSkillDict` 改为从 `skillState.mSkillDict` 动态生成（key 相同，value 改为 set()）

### Phase 5: 清理历史数据文件
- [ ] 删除 `错误数据/` 目录下的历史测试结果文件（result.xlsx 等）

### Phase 6: Git 初始化 & GitHub 上传
- [ ] 创建 `.gitignore`（排除 `__pycache__`, `*.pyc`, `错误数据/`, `data/`, `闲聊/`, `原始数据/`）
- [ ] `git init` + 初始提交
- [ ] 推送到 `https://github.com/littlebook1/yixing_tool`

## 文件说明

| 文件 | 说明 |
|------|------|
| `main.py` | 主窗口 YXWindow（2100+ 行，所有业务逻辑） |
| `state.py` | 全局状态类（filePathState/skillState/cleanTagState 等） |
| `augtool.py` | PyQt5 UI 自动生成代码 |
| `page*.py` | 各 Tab 的业务逻辑模块 |
| `trans.py` | 讯飞翻译 API 封装 |
| `chat.py` | 闲聊对话框逻辑 |
| `images_rc.py` | Qt 资源文件（图标/图片） |
| `mult.json` | 翻译缓存数据 |
