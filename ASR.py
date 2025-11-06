# --- ASR.py ---
import sounddevice as sd
import numpy as np
import queue
import time
from scipy.io.wavfile import write
import torchaudio
import torch
from transformers import WhisperProcessor, WhisperForConditionalGeneration

SAMPLING_RATE = 16000
PAUSE_DURATION = 1
FILENAME = "recorded.wav"

processor = WhisperProcessor.from_pretrained("openai/whisper-medium")
model = WhisperForConditionalGeneration.from_pretrained("openai/whisper-medium")
forced_decoder_ids = processor.get_decoder_prompt_ids(language="greek", task="transcribe")

q = queue.Queue()

def audio_callback(indata, frames, time_info, status):
    if status:
        print(status)
    q.put(indata.copy())

def record_audio_with_pause_detection(
    filename=FILENAME,
    samplerate=SAMPLING_RATE,
    pause_limit=PAUSE_DURATION,
    on_tick=None,
):
    print("🎤 Ξεκίνησε η εγγραφή... (μίλησε και σταμάτα για >1'' για να τελειώσει)")
    recording = []
    last_audio_time = time.time()
    start_time = last_audio_time

    with sd.InputStream(callback=audio_callback, channels=1, samplerate=samplerate):
        while True:
            try:
                data = q.get(timeout=0.5)
                audio = np.squeeze(data)
                recording.append(audio)

                level = float(np.sqrt(np.mean(np.square(audio))) + 1e-9)
                if on_tick is not None:
                    elapsed = time.time() - start_time
                    silence = time.time() - last_audio_time
                    on_tick(level, elapsed, silence)

                if np.max(np.abs(audio)) > 0.01:
                    last_audio_time = time.time()
                elif time.time() - last_audio_time > pause_limit:
                    print(" Τέλος εγγραφής λόγω παύσης...")
                    break

            except queue.Empty:
                if time.time() - last_audio_time > pause_limit:
                    print(" Τέλος εγγραφής λόγω παύσης...")
                    break

    audio_np = np.concatenate(recording, axis=0) if recording else np.zeros(1, dtype=np.float32)
    write(filename, samplerate, (audio_np * 32767).astype(np.int16))
    print(f" Αποθηκεύτηκε ως {filename}")
    return filename

def transcribe(filename=FILENAME):
    print(" Μεταγραφή...")
    speech_array, sampling_rate = torchaudio.load(filename)
    if sampling_rate != SAMPLING_RATE:
        resampler = torchaudio.transforms.Resample(orig_freq=sampling_rate, new_freq=SAMPLING_RATE)
        speech_array = resampler(speech_array)

    input_features = processor(speech_array[0], sampling_rate=SAMPLING_RATE, return_tensors="pt").input_features
    predicted_ids = model.generate(input_features, forced_decoder_ids=forced_decoder_ids)
    transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]
    print(" Μεταγραφή:", transcription)
    return transcription

def record_and_transcribe(on_tick=None):
    filename = record_audio_with_pause_detection(on_tick=on_tick)
    return transcribe(filename)

