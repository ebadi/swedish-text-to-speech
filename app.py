import sys
import wave
from piper.voice import PiperVoice

def text_to_speech(text, output_path):
    model_path = "/app/models/sv_SE-nst-medium.onnx"
    config_path = "/app/models/sv_SE-nst-medium.onnx.json"

    # Load the KBLab model
    voice = PiperVoice.load(model_path, config_path)
    
    with wave.open(output_path, "wb") as wav_file:
        wav_file.setnchannels(1) # Mono
        wav_file.setsampwidth(2) # 16-bit (2 bytes per sample)
        wav_file.setframerate(voice.config.sample_rate)
        
        # Iterate through the synthesis stream
        for chunk in voice.synthesize(text):
            wav_file.writeframes(chunk.audio_int16_bytes)

    print(f"Successfully generated speech to: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: docker run kblab-tts \"Your Swedish text\"")
        sys.exit(1)
    
    input_text = sys.argv[1]
    output_file = "/app/output/output.wav"
    
    text_to_speech(input_text, output_file)