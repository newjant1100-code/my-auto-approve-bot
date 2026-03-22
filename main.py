from pyrogram import Client, filters
from pyrogram.types import ChatJoinRequest
import asyncio

# မောင့်ရဲ့ အချက်အလက်များ
API_ID = 30805026
API_HASH = "1825c0ff51972ff0f5928a0a500c08ea"
BOT_TOKEN = "8572466710:AAGmdvrYpwxIZgqmYzzSdky5xXpG8vJXBxI"

app = Client(
    "auto_approve_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

# Join Request ကို လက်ခံပေးမယ့် Function
@app.on_chat_join_request()
async def auto_approve(client, request: ChatJoinRequest):
    try:
        # Request ပို့လာသူကို Approve လုပ်ခြင်း
        await client.approve_chat_join_request(
            chat_id=request.chat.id, 
            user_id=request.from_user.id
        )
        print(f"✅ Approved: {request.from_user.first_name}")
        
        # လက်ခံပြီးကြောင်း User ဆီကို Welcome Message လှမ်းပို့ခြင်း
        await client.send_message(
            request.from_user.id, 
            f"မင်္ဂလာပါ {request.from_user.first_name} ရေ...\n\nChannel ကို Join ခွင့်ပြုလိုက်ပါပြီ။ အခုပဲ ဇာတ်ကားတွေကို စိတ်ကြိုက်ကြည့်ရှုနိုင်ပါပြီခင်ဗျာ။ 🎥"
        )
    except Exception as e:
        print(f"❌ Error: {e}")

print("⚡ Bot က အသင့်ဖြစ်နေပါပြီ... Join Request များကို စောင့်ဆိုင်းနေပါတယ်!")
app.run()
