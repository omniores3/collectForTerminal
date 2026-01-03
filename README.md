# Telegram 群组搜索采集机器人 (SouhoBot)

一个基于 Telethon 的 Telegram 自动化机器人，用于批量搜索和采集 Telegram 群组信息。

## 功能特点

- 🔍 **批量关键词搜索**：支持自定义关键词列表，自动批量搜索 Telegram 群组
- 📊 **自动翻页**：智能识别搜索结果页面，自动点击"下一页"按钮
- 💾 **数据采集**：自动提取群组名称、链接和成员数量
- 🔄 **队列管理**：使用队列机制管理搜索任务，避免并发冲突
- 🛡️ **错误重试**：内置重试机制，提高稳定性
- 📡 **API 对接**：支持将采集的群组数据发送到指定 API

## 环境要求

- Python 3.7+
- Telegram 账号
- Telegram API 凭证（api_id 和 api_hash）

## 安装依赖

```bash
pip install telethon requests
```

或使用 requirements.txt：

```bash
pip install -r requirements.txt
```

## 配置说明

### 1. 获取 Telegram API 凭证

1. 访问 [https://my.telegram.org](https://my.telegram.org)
2. 使用您的手机号码登录
3. 进入 "API development tools"
4. 创建一个新应用，获取 `api_id` 和 `api_hash`

### 2. 修改配置参数

在 `souhobot.py` 文件中修改以下配置：

```python
# Telegram API 配置
api_id = YOUR_API_ID          # 替换为您的 api_id
api_hash = 'YOUR_API_HASH'    # 替换为您的 api_hash
phone_number = YOUR_PHONE     # 替换为您的手机号（国际格式，如：8613800138000）

# API 服务器配置
api_host = 'YOUR_API_HOST'    # 替换为您的 API 服务器地址
```

### 3. 自定义搜索关键词

修改 `key_worlds` 列表，添加您需要搜索的关键词：

```python
key_worlds = ['新闻', 'telegram', '社区', '闲聊', ...]
```

### 4. 调整搜索参数

```python
max_retries = 20    # 最大重试次数
max_pages = 50      # 每个关键词最大翻页数
```

## 使用方法

### 首次运行

```bash
python souhobot.py
```

首次运行时，程序会要求您：
1. 输入收到的验证码
2. 如果启用了两步验证，还需要输入密码

验证成功后，会在当前目录生成 `session_name.session` 文件，下次运行时无需再次登录。

### 后续运行

```bash
python souhobot.py
```

程序会自动：
1. 加载已保存的登录会话
2. 按顺序处理关键词队列
3. 自动搜索、翻页、采集数据
4. 将数据发送到配置的 API 服务器

## 工作流程

```
开始
  ↓
加载关键词队列
  ↓
发送搜索关键词到 @sosoo
  ↓
接收搜索结果
  ↓
解析群组信息（名称、链接、成员数）
  ↓
发送数据到 API 服务器
  ↓
检测"下一页"按钮
  ↓
点击翻页（最多 50 页）
  ↓
处理下一个关键词
  ↓
结束
```

## 数据格式

### 采集的数据格式

程序会从搜索结果中提取以下信息：
- **群组名称**：方括号内的内容
- **群组链接**：t.me/ 后的用户名
- **成员数量**：数字 + K/k 表示的成员数（自动转换为实际数字）

示例：`[技术交流群](https://t.me/tech_group) 5.2K` 
- 群组名称：技术交流群
- 群组链接：tech_group
- 成员数量：5200

### API 请求格式

```
GET /api/groups/insert.html?groupusername={群组用户名}
```

## 输出文件

程序会在当前目录生成 `output.txt` 文件，记录所有采集的群组信息。

## 注意事项

⚠️ **重要提示**

1. **遵守 Telegram 使用条款**：请确保您的使用符合 Telegram 的服务条款
2. **频率限制**：程序内置了延迟机制（25秒），避免触发 Telegram 的反垃圾机制
3. **账号安全**：
   - 不要分享您的 `api_id`、`api_hash` 和 `session` 文件
   - 建议使用专门的账号进行自动化操作
   - 避免在公共代码仓库中提交敏感信息
4. **API 配置**：确保您的 API 服务器可以正常访问
5. **网络环境**：建议在稳定的网络环境下运行

## 常见问题

### Q: 提示 "phone_code_invalid" 错误
A: 验证码输入错误或已过期，请重新运行程序获取新的验证码。

### Q: 程序卡住不动
A: 可能是网络问题或 Telegram 服务器响应慢，程序会自动重试。如果长时间无响应，可以重启程序。

### Q: 如何停止程序
A: 按 `Ctrl+C` 可以安全停止程序。

### Q: session 文件丢失怎么办
A: 重新运行程序，按照首次运行的步骤重新登录即可。

### Q: 可以同时运行多个实例吗
A: 不建议。同一个账号同时运行多个实例可能导致冲突或被 Telegram 限制。

## 技术细节

### 使用的库

- **Telethon**：Telegram 客户端库，用于与 Telegram API 交互
- **asyncio**：异步 I/O 框架，处理并发操作
- **requests**：HTTP 库，用于发送 API 请求
- **re**：正则表达式，用于解析群组信息

### 事件处理

程序监听以下 Telegram 事件：
- `NewMessage`：新消息事件
- `MessageEdited`：消息编辑事件
- `CallbackQuery`：按钮点击事件

## 许可证

本项目仅供学习和研究使用。使用本工具时，请遵守相关法律法规和 Telegram 服务条款。

## 免责声明

本工具仅用于技术研究和学习目的。使用者应当遵守当地法律法规以及 Telegram 的使用条款。作者不对使用本工具造成的任何后果负责。

## 贡献

欢迎提交 Issue 和 Pull Request！

## 联系方式

如有问题或建议，请通过 GitHub Issues 联系。
