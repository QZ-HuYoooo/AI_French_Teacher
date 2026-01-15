import whisper

def transcribe(audio_file_path,language=None):
    model = whisper.load_model("base")
    if language is None or language=="None":
        result = model.transcribe(audio_file_path)
    else:
        result = model.transcribe(audio_file_path,language=language)
    return result

if __name__ == "__main__":
    print(transcribe("src\\input_fr.wav", "fr"))