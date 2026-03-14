# telegrambot
telegram bot to catch key words from channels
# Telegram 频道实时监控使用文档

## 📋 概述

这是一个基于 Telethon 的 Telegram 频道实时监控程序，专门用于监控 `` 频道。采用事件驱动架构，实现秒级实时响应。

## 🎯 核心功能

- ✅ **实时监控**：事件驱动，秒级响应新消息
- ✅ **编辑监控**：捕获消息编辑事件
- ✅ **详细字段**：打印完整的消息信息
- ✅ **扩展接口**：预留自定义业务逻辑接口
- ✅ **低风控**：减少API调用频率

## 🔧 安装配置

### 1. 环境要求
```bash
Python 3.6+
pip install telethon
```

### 2. 配置参数
编辑 `telegrambot.py` 文件中的配置区：

```python
# -------------------------- 配置区 --------------------------
API_ID = 123456  # 从 my.telegram.org 获取
API_HASH = "你的API_HASH"  # 从 my.telegram.org 获取
SESSION_NAME = "tg_safe_session"  # 会话文件名
TARGET_CHAT = ""  # 监控的频道
# -----------------------------------------------------------
```

### 3. 获取 API 凭据
1. 访问 [my.telegram.org](https://my.telegram.org)
2. 登录你的 Telegram 账号
3. 创建应用获取 `API_ID` 和 `API_HASH`
4. 将凭据填入配置文件

## 🚀 使用方法

### 首次运行
```bash
python3 telegrambot.py
```

1. **输入手机号**：程序会提示输入手机号（格式：+86xxx）
2. **输入验证码**：Telegram 发送的验证码
3. **自动登录**：生成会话文件，后续自动登录

### 后续运行
```bash
python3 telegrambot.py
```
- 自动使用已保存的会话登录
- 直接开始监控

## 📊 输出格式

### 新消息触发
```
==================================================
📩 新消息/编辑事件触发 | 时间：14:30:25
==================================================
🔢 消息ID (msg.id)：123456
👤 发送者ID (msg.sender_id)：987654321
📝 原始文本 (msg.raw_text)：BTC套利机会出现！
📄 格式化文本 (msg.text)：BTC套利机会出现！
📅 发送时间 (msg.date)：2026-03-08 14:30:25+00:00
🕒 编辑时间 (msg.edit_date)：未编辑
🔗 消息链接 (msg.link)：https://t.me/A8clubNadoBot/123456
🏷️  消息类型 (msg.media)：None
📎 回复ID (msg.reply_to_msg_id)：无回复
```

### 消息编辑触发
```
🔄 消息 123456 已编辑
==================================================
📩 新消息/编辑事件触发 | 时间：14:31:10
==================================================
🔢 消息ID (msg.id)：123456
👤 发送者ID (msg.sender_id)：987654321
📝 原始文本 (msg.raw_text)：
📄 格式化文本 (msg.text)：
📅 发送时间 (msg.date)：2026-03-08 14:30:25+00:00
🕒 编辑时间 (msg.edit_date)：2026-03-08 14:31:10+00:00
🔗 消息链接 (msg.link)：https://t.me/A8clubNadoBot/123456
🏷️  消息类型 (msg.media)：None
📎 回复ID (msg.reply_to_msg_id)：无回复
```

## 🔍 字段说明

| 字段 | 说明 | 示例 |
|------|------|------|
| **msg.id** | 消息唯一标识 | 123456 |
| **msg.sender_id** | 发送者ID | 987654321 |
| **msg.raw_text** | 原始未格式化文本 | "" |
| **msg.text** | 格式化后的文本 | "" |
| **msg.date** | 发送时间（带时区） | 2026-03-08 14:30:25+00:00 |
| **msg.edit_date** | 编辑时间 | 2026-03-08 14:31:10+00:00 |
| **msg.link** | 消息直接链接 | https://t.me/A8clubNadoBot/123456 |
| **msg.media** | 媒体类型 | MessageMediaPhoto/None |
| **msg.reply_to_msg_id** | 回复的消息ID | 123455 |

## 🎯 自定义扩展

### 关键词触发
在 `handler_new` 函数中添加自定义逻辑：

```python
@client.on(events.NewMessage(chats=TARGET_CHAT))
async def handler_new(event):
    msg = event.message
    print_message_fields(msg)
    
    # -------------------------- 自定义逻辑 --------------------------
    # 示例1：关键词触发
    if "套利" in msg.raw_text:
        await client.send_message("me", f"🚨 套利信号：{msg.raw_text[:50]}")
    
    # 示例2：价格监控
    if "$" in msg.raw_text and "BTC" in msg.raw_text:
        await client.send_message("me", f"💰 BTC价格信息：{msg.raw_text}")
    
    # 示例3：转发到其他频道
    # if "重要" in msg.raw_text:
    #     await client.send_message("@other_channel", msg.text)
    # ----------------------------------------------------------------
```

### 更多字段扩展
可以添加更多消息字段到 `print_message_fields` 函数：

```python
# 在函数中添加更多字段
print(f"📌 置顶状态：{msg.is_pinned}")
print(f"👁️ 已读状态：{msg.is_read}")
print(f"🔄 转发状态：{msg.fwd_from}")
print(f"👥 群组信息：{msg.to_id}")
print(f"🏷️ 消息标签：{msg.entities}")
```

## ⚠️ 注意事项

### 安全提醒
- 🔒 **保护API凭据**：不要泄露 API_ID 和 API_HASH
- 🛡️ **使用测试账号**：建议使用专门的测试账号
- 📁 **保护会话文件**：`tg_safe_session` 包含登录信息

### 合规提醒
- ⚠️ **遵守ToS**：使用自动化脚本可能违反Telegram服务条款
- 🌍 **地区限制**：某些地区可能限制Telegram使用
- 📱 **账号安全**：避免主账号使用，防止封号

### 技术提醒
- 🌐 **网络稳定**：确保稳定的网络连接
- 💾 **定期备份**：备份重要数据和配置
- 🔄 **版本更新**：保持 telethon 库更新

## 🛠️ 故障排除

### 常见问题

#### 1. 登录失败
```
ERROR: telethon.errors.rpcerror_errors.FloodWaitError
```
**解决方案**：等待一段时间后重试，降低操作频率

#### 2. 无法访问频道
```
ERROR: telethon.errors.rpcerror_errors.ChannelPrivateError
```
**解决方案**：检查频道是否公开，或确认账号已加入频道

#### 3. 会话文件损坏
```
ERROR: telethon.errors.rpcerror_errors.AuthKeyError
```
**解决方案**：删除 `tg_safe_session` 文件，重新登录

#### 4. 消息无输出
**可能原因**：
- 频道没有新消息
- 网络连接问题
- 配置错误

### 调试方法

#### 启用详细日志
```python
logging.basicConfig(
    level=logging.DEBUG,  # 改为 DEBUG
    format="[%(levelname)s] %(name)s: %(message)s"
)
```

#### 手动测试连接
```python
# 在 main() 函数中添加测试代码
chat = await client.get_entity(TARGET_CHAT)
print(f"频道信息：{chat.title}")
```

## 📈 性能优化

### 降低资源消耗
```python
# 限制监听的频道
TARGET_CHAT = ""  # 单一频道

# 调整日志级别
logging.basicConfig(level=logging.WARNING)  # 只记录警告
```

### 提高响应速度
```python
# 事件过滤器优化
@client.on(events.NewMessage(chats=TARGET_CHAT, incoming=True))
async def handler_new(event):
    # 只处理传入的新消息
    pass
```

## 📞 技术支持

### 库文档
- [Telethon 官方文档](https://docs.telethon.dev/)
- [Telegram Bot API](https://core.telegram.org/bots/api)

### 社区支持
- [Telethon GitHub](https://github.com/LonamiWebs/Telethon)
- [Telegram 开发者群组](https://t.me/pythontelegramgroup)

---

## 📄 许可证

本项目仅供学习和研究使用，请遵守相关法律法规和Telegram服务条款。

---

**🚀 现在你可以开始使用实时监控了！**
