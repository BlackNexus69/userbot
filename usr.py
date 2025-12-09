from pyrogram import Client, filters
from pyrogram.types import Message

# Aponar deya API credentials
API_ID = 35000041
API_HASH = "5ef55ded611316bceea64511296893da" 

# Session file-er janya naam
SESSION_NAME = "business_userbot"

# Client toiri kora
app = Client(
    SESSION_NAME, 
    api_id=API_ID, 
    api_hash=API_HASH
)

@app.on_message(filters.command("id", prefixes=["/", "!"]) & filters.me)
async def get_ids_info(client: Client, message: Message):
    """
    User ba Chat ID ebong tar Name, Username dekhanor janya command.
    Command: /id
    """
    
    # Kothay command-ti byabahar kora holo, tar details
    chat_id = message.chat.id
    chat_type = message.chat.type.name
    chat_title = message.chat.title if message.chat.title else "Nijoshsho Chat"
    
    # Default hishebe, jodi Reply kora na hoy, tahole nijossho chat/group info dekhanor janya
    target = None
    
    # Jodi command-ti kono message-ke 'Reply' kore tobe
    if message.reply_to_message:
        target = message.reply_to_message.from_user
        
    # Jodi Reply na kore, kintu private chat-e byabahar kora hoy tobe
    elif message.chat.type in (filters.ChatType.PRIVATE):
        target = message.chat
        
    # Jodi Reply na kore, kintu group-e byabahar kora hoy tobe, nijer info dekhabe
    elif message.chat.type in (filters.ChatType.GROUP, filters.ChatType.SUPERGROUP):
        target = message.from_user
        

    reply_text = f"**🌐 Ei Chat-er Information:**\n"
    reply_text += f"━━━━━━━━━━━━━━━━━━━━\n"
    reply_text += f"▫️ **Chat ID:** `{chat_id}`\n"
    reply_text += f"▫️ **Type:** `{chat_type}`\n"
    reply_text += f"▫️ **Title:** `{chat_title}`\n"
    
    if target:
        # Target user/chat-er details extract kora
        target_id = target.id
        target_first_name = target.first_name if hasattr(target, 'first_name') else target.title
        target_username = f"@{target.username}" if hasattr(target, 'username') and target.username else "Nai"
        target_is_bot = target.is_bot if hasattr(target, 'is_bot') else "Nai"
        
        reply_text += f"\n**👤 Target User/Entity Information:**\n"
        reply_text += f"━━━━━━━━━━━━━━━━━━━━\n"
        reply_text += f"▪️ **User ID:** `{target_id}`\n"
        reply_text += f"▪️ **Name:** `{target_first_name}`\n"
        reply_text += f"▪️ **Username:** `{target_username}`\n"
        reply_text += f"▪️ **Is Bot?** `{target_is_bot}`\n"
    
    # Command-ti delete kora (UserBot-er ekta professional feature)
    await message.delete()

    # Information-ti pathano
    await client.send_message(
        chat_id=chat_id,
        text=reply_text
    )
    print(f"Chat ID {chat_id}-er janya ID details pathano holo.")

if __name__ == "__main__":
    print("Professional Telegram UserBot chalu hochche...")
    app.run()
    
# Code End
