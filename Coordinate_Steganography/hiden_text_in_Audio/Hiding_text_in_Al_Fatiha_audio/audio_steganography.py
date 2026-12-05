import wave
import struct
import sys
from pathlib import Path

BASE_DIR = Path(__file__).parent

def hide_message(input_wav, output_wav, message):
    data = message.encode("utf-8")
    packet = struct.pack(">I", len(data)) + data
    bits = [(byte >> shift) & 1 for byte in packet for shift in range(7, -1, -1)]

    with wave.open(input_wav, "rb") as audio:
        params = audio.getparams()
        frames = bytearray(audio.readframes(audio.getnframes()))

    if params.sampwidth != 2 or params.nchannels != 1:
        raise ValueError("Input must be 16-bit, mono PCM WAV.")
    if len(bits) > len(frames) // 2:
        raise ValueError("Message is too large for this audio.")

    for i, bit in enumerate(bits):
        pos = i * 2
        frames[pos] = (frames[pos] & 0xFE) | bit

    with wave.open(output_wav, "wb") as audio:
        audio.setparams(params)
        audio.writeframes(frames)

def extract_message(input_wav):
    with wave.open(input_wav, "rb") as audio:
        params = audio.getparams()
        frames = audio.readframes(audio.getnframes())

    if params.sampwidth != 2 or params.nchannels != 1:
        raise ValueError("Input must be 16-bit, mono PCM WAV.")

    def read_bytes(start_bit, count):
        result = bytearray()
        for start in range(start_bit, start_bit + count * 8, 8):
            value = 0
            for j in range(8):
                value = (value << 1) | (frames[(start + j) * 2] & 1)
            result.append(value)
        return result

    length = struct.unpack(">I", read_bytes(0, 4))[0]
    return bytes(read_bytes(32, length)).decode("utf-8")



def check_audio(input_wav):
    with wave.open(str(input_wav), "rb") as audio:
        print("مشخصات فایل صوتی:")
        print("تعداد کانال‌ها:", audio.getnchannels())
        print("عمق بیت:", audio.getsampwidth() * 8)
        print("نرخ نمونه‌برداری:", audio.getframerate())
        print("مدت زمان:", audio.getnframes() / audio.getframerate(), "ثانیه")



if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "extract":
        print(extract_message(sys.argv[2]))
    else:
        check_audio(BASE_DIR / "original_pcm.wav")
        hide_message(
            str(BASE_DIR/"original_pcm.wav"),
            str(BASE_DIR/"Al_Fatiha_with_hidden_message.wav"),
            "من فردا به دانشگاه نمی آیم."
        )
        print("Message hidden successfully.")
