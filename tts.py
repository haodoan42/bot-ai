import asyncio
import tempfile
import os
import re
import edge_tts
from playsound import playsound

# --- Hàm tách văn bản ---
def split_text(text):
    """Tách đoạn văn bản thành câu nhỏ để phát mượt."""
    parts = re.split(r'(?<=[.!?])\s+', text)
    return [p.strip() for p in parts if p.strip()]

# --- Class TTS dùng Edge-TTS ---
class VietEdgeTTS:
    def __init__(self, voice="vi-VN-HoaiMyNeural"):
        self.voice = voice
        # print(f"Đang khởi tạo Edge-TTS ({voice})...")

    async def generate_chunk(self, sentence):
        """Sinh file âm thanh cho từng câu."""
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
        filename = tmp.name
        tmp.close()

        communicate = edge_tts.Communicate(sentence, self.voice)
        await communicate.save(filename)
        return filename

# --- Streaming song song ---
async def text_to_speak(text):
    """Phát từng đoạn trong khi sinh đoạn kế tiếp."""
    tts_model = VietEdgeTTS()  # ✅ tạo model ngay tại đây
    chunks = split_text(text)
    if not chunks:
        return

    # print(f"Streaming {len(chunks)} đoạn tiếng Việt...")

    current_task = asyncio.create_task(tts_model.generate_chunk(chunks[0]))

    for i in range(len(chunks)):
        filename = await current_task

        if i + 1 < len(chunks):
            current_task = asyncio.create_task(tts_model.generate_chunk(chunks[i + 1]))

        # print(f"Phát đoạn {i+1}: {chunks[i]}")
        try:
            playsound(filename)
        except Exception as e:
            print(f"Lỗi phát âm thanh: {e}")

        try:
            os.remove(filename)
        except:
            pass

    # print("Đã đọc xong toàn bộ văn bản.")
