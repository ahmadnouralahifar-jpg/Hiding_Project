
import wave
import struct
from pathlib import Path

BASE_DIR = Path(__file__).parent


def extract_message(input_wav):

    with wave.open(str(input_wav), "rb") as audio:
        params = audio.getparams()
        frames = audio.readframes(audio.getnframes())

    if params.sampwidth != 2 or params.nchannels != 1:
        raise ValueError("فایل باید WAV تک‌کاناله و 16 بیتی باشد.")

    def read_bytes(start_bit, count):
        result = bytearray()

        for start in range(start_bit, start_bit + count * 8, 8):
            value = 0

            for j in range(8):
                bit = frames[(start + j) * 2] & 1
                value = (value << 1) | bit

            result.append(value)

        return result

    # خواندن طول پیام
    length = struct.unpack(">I", read_bytes(0, 4))[0]

    # استخراج متن
    message_bytes = read_bytes(32, length)

    return message_bytes.decode("utf-8")


if __name__ == "__main__":

    audio_file = (
    BASE_DIR
    / "Hiding_text_in_Al_Fatiha_audio"
    / "Al_Fatiha_with_hidden_message.wav"
)

    message = extract_message(audio_file)

    print("پیام استخراج‌شده:")
    print(message)
