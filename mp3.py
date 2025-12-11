from pydub import AudioSegment

arquivo_wav = "audio.wav"
arquivo_mp3 = "audio.mp3"

audio = AudioSegment.from_wav(arquivo_wav)
audio.export(arquivo_mp3, format="mp3")

print("✅ Conversão finalizada com sucesso!")
