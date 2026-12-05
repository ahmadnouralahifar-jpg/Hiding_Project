import wave
import struct
import sys
from pathlib import Path
import soundfile as sf
import numpy as np

BASE_DIR = Path(__file__).parent

def convert_audio(input_file, output_file):

    audio, sample_rate = sf.read(input_file)

    # تبدیل صدای استریو به مونو
    if audio.ndim == 2:
        audio = audio.mean(axis=1)

    # تبدیل به WAV شانزده بیتی
    sf.write(
        output_file,
        audio,
        sample_rate,
        subtype="PCM_16"
    )

    print("تبدیل فایل صوتی با موفقیت انجام شد.")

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

if __name__ == "__main__":

    convert_audio(
        str(BASE_DIR / "Besme_Alah.wav"),
        str(BASE_DIR / "Besme_Alah_Converted.wav")
    )

    hide_message(
        str(BASE_DIR / "Besme_Alah_Converted.wav"),
        str(BASE_DIR / "output.wav"),
        "من فردا به دانشگاه نمی آیم."
    )