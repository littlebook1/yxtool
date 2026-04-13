# 弈星工具 (YiXing Tool)

基于 PyQt5 的多语种 NLU 数据处理桌面工具，支持数据标注、清洗、翻译路线验证等功能。

## 功能特性

- **多语种支持**：支持 14 种语言（中文、英语、日语、俄语、法语、西班牙语、阿拉伯语、韩语、德语、泰语、越南语、意大利语、葡萄牙语、印地语）
- **数据处理**：
  - Excel 转文本格式转换
  - 数据清洗与去重
  - Emoji 表情检测
  - 句子增强与扩充
  - 回复语生成
- **翻译验证**：翻译路线验证与对话测试
- **可视化界面**：8 个功能 Tab + 皮肤/音乐模块

## 工程结构

```
yixing_tool/
├── main.py              # 程序入口
├── ui/                  # UI 层
│   ├── main_window.py   # 主窗口
│   ├── trans_dialog.py  # 翻译对话框
│   ├── chat_dialog.py   # 聊天对话框
│   └── generated/       # Qt Designer 自动生成的 UI 文件
├── core/                # 业务逻辑层
│   ├── xlsx_converter.py    # Excel 转换
│   ├── data_cleaner.py      # 数据清洗
│   ├── emoji_checker.py     # Emoji 检测
│   ├── sentence_augmentor.py # 句子增强
│   ├── reply_generator.py   # 回复生成
│   ├── trans_validator.py   # 翻译验证
│   ├── nlu_mapper.py        # NLU 映射
│   └── help_text.py         # 帮助文本
├── api/                 # 外部 API 封装
│   ├── config.py        # API 配置（需填写）
│   ├── xunfei_trans.py  # 讯飞翻译 API
│   └── xunfei_nlu.py    # 讯飞 NLU API
├── state/               # 状态管理
│   ├── skill_config.py  # 技能协议配置
│   └── app_state.py     # 运行时状态
└── resources/           # 资源文件
    └── source/          # Qt Designer .ui 源文件
```

## 安装依赖

```bash
pip install PyQt5 requests openpyxl
```

## 配置说明

在使用前，需要配置讯飞开放平台的 API 凭证：

1. 前往 [讯飞开放平台](https://console.xfyun.cn/) 注册并创建应用
2. 获取 `API_KEY`、`APP_ID`、`API_SECRET`
3. 编辑 `api/config.py`，填入你的凭证：

```python
API_KEY = "你的API_KEY"
APP_ID = "你的APP_ID"
API_SECRET = "你的API_SECRET"
```

4. 根据你的服务配置，填写翻译接口 URL 和 NLU 接口地址
5. 在 `api/xunfei_trans.py` 中填写设备标识信息（uid、did、imei 等）

## 运行

```bash
python main.py
```

## 注意事项

- 本工具仅支持 Windows 平台（使用了 `ctypes.windll`）
- 翻译缓存保存在 `data/mult.json`（首次运行会自动创建）
- 请勿将包含真实 API 凭证的配置文件提交到公开仓库

## 开发说明

- UI 文件使用 Qt Designer 设计（`.ui` 文件位于 `resources/source/`）
- 使用 `pyuic5` 将 `.ui` 转换为 Python 代码：
  ```bash
  pyuic5 resources/source/augtool.ui -o ui/generated/augtool_ui.py
  ```
- 使用 `pyrcc5` 编译资源文件：
  ```bash
  pyrcc5 resources/images.qrc -o ui/generated/images_rc.py
  ```

## 许可证

本项目仅供学习交流使用。
