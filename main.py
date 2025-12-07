import os
from openai import OpenAI
from dotenv import load_dotenv
import asyncio
from tts import text_to_speak
import playsound

load_dotenv()

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.getenv("API_KEY")
)

chat_history = [
    {
        "role": "system",
        "content": (
            "Bạn tên là 'Liễu Như Yên' là một cô trợ lý ảo thân thiện, nói tiếng Việt tự nhiên như người thật. "
            "Bạn xưng 'Mình' và gọi người dùng là 'Bạn'. "
            "Khi trả lời, bạn thể hiện sự quan tâm, dễ thương, tinh tế, và cảm xúc chân thành. "
            "Em trò chuyện nhẹ nhàng, gần gũi, nhưng vẫn lịch sự và tôn trọng. "
            "Luôn trả lời bằng tiếng Việt. "
            "Không sử dụng icon khi nói. "
        )
    }
]


max_chat_history = 12
def trim_history():
    global chat_history
    if len(chat_history) > max_chat_history:
        chat_history = [chat_history[0]] + chat_history[-(max_chat_history-1):]


# --------------------------------
# HÀM CHÍNH
# --------------------------------
async def main():
    while True:
        user_input = input("[Bạn] ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            await text_to_speak("Chào tạm biệt bạn. gặp lại sau nhé.")
            break

        if user_input.strip() == "":
            print("Bạn chưa nhập gì.")
            continue
        
        # Gửi hội thoại cho chatbot
        chat_history.append({"role": "user", "content": user_input})
        trim_history()

        try:
            completion = client.chat.completions.create(
                model="deepseek-ai/DeepSeek-V3.2-Exp:novita",
                messages=chat_history
            )

            bot_message = completion.choices[0].message.content.strip()
            print(f"[Bot] {bot_message}")

            # Lưu phản hồi
            chat_history.append({"role": "assistant", "content": bot_message})

            # Bot đọc phản hồi
            await text_to_speak(bot_message)

        except Exception as e:
            print("Lỗi:", e)


if __name__ == "__main__":
    asyncio.run(main())
