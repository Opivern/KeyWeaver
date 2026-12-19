# KeyWeaver · 一次性密码生成与检测工具

基于 Python 和 PyQt5 开发的桌面应用程序，用于生成高强度随机密码并检测密码强度。程序默认完全离线运行，不保存、不上传任何生成的密码。

## 功能特点

- **生成随机密码**：可自定义长度，以及是否包含小写字母、大写字母、数字和符号。
- **检测密码强度**：支持手动输入密码检测，或对刚生成的密码进行强度检测，强度分为四等并给出改进建议。
- **本地 API 接口**：可在界面中开启本地 HTTP API，供其他程序调用生成密码（默认端口 `25698`）。
- **完全离线**：不提供任何密码存储与恢复功能，适合高密级场景。
- **Windows 7 兼容构建**：发布工作流使用 Python 3.8 构建 Windows 可执行文件，保留对旧版 Windows 的支持。

## 环境要求

- Python 3.8 及以上
- 依赖见 `requirements.txt`（PyQt5、fastapi、uvicorn、zxcvbn、pyperclip 等）

## 运行

```bash
pip install -r requirements.txt
python main.py
```

## 本地 API 示例

在程序界面开启 API 后调用：

```python
import requests

response = requests.post(
    "http://localhost:25698/generate-password/",
    json={
        "length": 12,
        "lowercase": True,
        "uppercase": True,
        "digits": True,
        "punctuation": True,
    },
)
print(response.json().get("password"))
```

## 项目结构

| 路径 | 说明 |
|---|---|
| `main.py` | 程序入口 |
| `code.py` | 主界面与交互逻辑 |
| `password_generation.py` | 密码生成核心 |
| `password_strength.py` | 密码强度评估与中文建议 |
| `password_generator_api.py` | FastAPI 本地接口 |
| `random_number.py` | 随机数据增强 |
| `test/` | 测试脚本 |

## 自行打包

项目使用 cx_Freeze 打包，发布工作流见 `.github/workflows/release.yml`：

```bash
pip install cx_Freeze
python setup.py build
```

## 许可证

由于本项目使用 PyQt5（GPL），源码同样采用 [GPL-3.0](LICENSE) 许可证。

## 相关链接

- 本仓库：<https://github.com/Opivern/KeyWeaver>
- [Opivern 项目索引](https://github.com/Opivern/Index)
