from telethon import TelegramClient
import asyncio
import random

# ========================
# CONFIG
# ========================
api_id = 34543189
api_hash = '1eb3543e93563327e0863f834dcce534'

group = "airdropnexgendiscussion"  # ganti link grup

# ========================
# PESAN
# ========================
pesan_list = [
"""🔥 BONUS FUTURES $10 🔥

• Cuma depo (tanpa kejar volume)
• Leverage bebas
• Voucher bisa dipakai berkali-kali
• Kecuali kalau kena liquid

📩 DM Richard untuk lebih lanjut
👉 @hasianku963

Gaskeun sekarang 🚀""",

"""🚀 BONUS MASIH AKTIF 🚀

Tanpa volume!
Langsung pakai 💸
Leverage bebas 🔥

📩 Chat sekarang:
👉 @hasianku963"""
]

# ========================
# CLIENT
# ========================
client = TelegramClient('session', api_id, api_hash)

# ========================
# MAIN LOOP
# ========================
async def main():
    while True:
        pesan = random.choice(pesan_list)
        try:
            await client.send_message(group, pesan)
            print("✅ Pesan terkirim")
        except Exception as e:
            print("❌ Error:", e)

        delay = random.randint(600, 900)  # 10–15 menit (AMAN)
        print(f"⏳ Tunggu {delay} detik...")
        await asyncio.sleep(delay)

# ========================
# RUN
# ========================
with client:
    client.loop.run_until_complete(main())