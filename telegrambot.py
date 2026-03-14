# -*- coding: utf-8 -*-
"""
Telegram 单一频道实时监控（低风控、秒级）
核心功能：
1. 实时监听新消息/编辑消息
2. 打印所有核心字段（ID、时间、文本、ID、链接等）
3. 可扩展自定义业务逻辑
"""
import logging
from datetime import datetime
from telethon import TelegramClient, events
from telethon.tl.types import Message

# -------------------------- 配置区 --------------------------
# 1. 从 my.telegram.org 获取你的 API 信息
API_ID = 30405471  # 替换为你的 API_ID
API_HASH = ""  # 替换为你的 API_HASH
SESSION_NAME = "tg_safe_session"  # 会话文件名，不会封
TARGET_CHAT = ""  # 监控的单一频道
# -----------------------------------------------------------

# 配置日志（方便排查问题）
logging.basicConfig(
    format="[%(levelname) 5s/%(asctime)s] %(name)s: %(message)s",
    level=logging.WARNING
)

# 初始化客户端
client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

def print_message_fields(msg: Message):
    """打印消息的所有核心字段，方便你后续处理"""
    print("\n" + "="*50)
    print(f"📩 新消息/编辑事件触发 | 时间：{datetime.now().strftime('%H:%M:%S')}")
    print("="*50)
    
    # 核心基础字段
    print(f"🔢 消息ID (msg.id)：{msg.id}")
    print(f"👤 发送者ID (msg.sender_id)：{msg.sender_id}")
    try:
        link = f"https://t.me/{TARGET_CHAT}/{msg.id}" if msg.id else "无链接"
    except:
        link = "无链接"
    print(f"🔗 消息链接：{link}")
    print(f"�� 原始文本 (msg.raw_text)：{msg.raw_text}")
    print(f"📄 格式化文本 (msg.text)：{msg.text}")
    print(f"📅 发送时间 (msg.date)：{msg.date}")  # 带时区的时间对象
    print(f"🕒 编辑时间 (msg.edit_date)：{msg.edit_date or '未编辑'}")
    
    # 扩展字段（根据消息类型获取）
    print(f"🏷️  消息类型 (msg.media)：{type(msg.media).__name__ if msg.media else 'None'}")
    print(f"📎 回复ID (msg.reply_to_msg_id)：{msg.reply_to_msg_id or '无回复'}")
    
    # 如果你需要更多字段，可在此扩展，例如：
    # print(f"📌 置顶状态：{msg.is_pinned}")
    # print(f"🔖 消息实体：{msg.to_id}")

async def main():
    """启动监控"""
    await client.start()  # 首次运行需手机验证码登录
    print(f"✅ 已登录，开始监控频道：{TARGET_CHAT}")
    
    # 1. 监听新消息
    @client.on(events.NewMessage(chats=TARGET_CHAT))
    async def handler_new(event):
        msg = event.message
        print_message_fields(msg)
        # -------------------------- 自定义逻辑 --------------------------
        # 示例：如果消息包含"关键词"，执行某个操作
        # if "关键词" in msg.raw_text:
        #     await client.send_message("me", f"🚨 触发关键词：{msg.raw_text[:50]}")
        # ----------------------------------------------------------------
    
    # 2. 监听消息编辑（可选，如需监控编辑内容可保留）
    @client.on(events.MessageEdited(chats=TARGET_CHAT))
    async def handler_edit(event):
        msg = event.message
        print(f"\n🔄 消息 {msg.id} 已编辑")
        print_message_fields(msg)
    
    await client.run_until_disconnected()  # 保持运行

if __name__ == "__main__":
    with client:
        client.loop.run_until_complete(main())