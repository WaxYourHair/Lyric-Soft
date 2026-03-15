import sys
import time
import os
import ctypes

# Set console to UTF-8
os.system('chcp 65001 > nul')

# Kode Warna ANSI
PINK = '\033[95m'
WHITE = '\033[97m'
CYAN = '\033[96m'
BOLD = '\033[1m'
ITALIC = '\033[3m'
RESET = '\033[0m'

AUDIO_FILE = "soft.mp3"
# Tentukan berapa lama program harus tetap hidup (dalam detik)
# Contoh: 194 detik untuk lagu penuh
TOTAL_WAIT = 64 

def play_audio(audio_path):
    try:
        winmm = ctypes.windll.winmm
        mci_path = audio_path.replace("\\", "\\\\")
        winmm.mciSendStringW(f'open "{mci_path}" type mpegvideo alias lany_music', None, 0, 0)
        winmm.mciSendStringW('play lany_music', None, 0, 0)
        return True
    except Exception:
        return False

def stop_audio():
    try:
        winmm = ctypes.windll.winmm
        winmm.mciSendStringW('stop lany_music', None, 0, 0)
        winmm.mciSendStringW('close lany_music', None, 0, 0)
    except Exception:
        pass

def lany_soft_lyrics():
    lyrics = [
        [0, 0.0, "But I'm the only one that gets to", WHITE],
        [0, 6.0, "Take you upstairs", PINK],
        [0, 8.50, "Closer to heaven", PINK],
        [0, 10.50, "Tell you how beautiful you are", PINK],
        [0, 15.50, "Lips like a prayer", CYAN],
        [0, 18.50, "Undone in your presence", CYAN],
        [0, 22.00, "Worship your body in the dark", WHITE],
        [0, 25.00, "You're so soft", PINK],
        [0, 27.50, "Nothing about you ever hurts me", PINK],
        [0, 30.50, "You're so soft", PINK],
        [0, 33.00, "I'm a lover at your mercy", PINK],
        [0, 47.15, "You're so soft", PINK],
        [0, 49.15, "Nothing about you ever hurts me", PINK],
        [0, 52.00, "You're so soft", PINK],
        [0, 54.00, "I'm a lover at your mercy", PINK],
    ]

    script_dir = os.path.dirname(os.path.abspath(__file__))
    audio_path = os.path.join(script_dir, AUDIO_FILE)

    if os.path.exists(audio_path):
        play_audio(audio_path)
    
    start_time = time.time()
    print(f"\n{BOLD}{PINK}🎵 LANY - Soft 🎵{RESET}\n")

    for i in range(len(lyrics)):
        m, s, line, color = lyrics[i]
        target_time = m * 60 + s
        
        while time.time() - start_time < target_time:
            time.sleep(0.01)

        sys.stdout.write(color)
        
        if i < len(lyrics) - 1:
            next_m, next_s, _, _ = lyrics[i+1]
            duration = (next_m * 60 + next_s) - target_time
        else:
            duration = 3.0
        
        char_speed = min(0.08, duration / len(line))
        
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(char_speed)
        
        print(RESET)

    # Menunggu "diam-diam" sampai lagu benar-benar selesai
    elapsed = time.time() - start_time
    if elapsed < TOTAL_WAIT:
        try:
            # Tetap hidup tanpa memunculkan teks apa pun
            time.sleep(TOTAL_WAIT - elapsed)
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    try:
        lany_soft_lyrics()
    finally:
        stop_audio()