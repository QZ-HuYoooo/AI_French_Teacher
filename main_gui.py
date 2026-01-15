import tkinter as tk
from tkinter import scrolledtext
from core.LLM.chat_func import request_answer
from core.stt.Whisper_func import transcribe
from core.tts.edge_tts_func import synthesize_speech
import pyaudio
import wave
import threading
import pygame

#Set record parameter
system_prompt = "你是一个专业的法语学习AI聊天助手,名字叫做Baptiste Dupuis.注意以下几点内容: 1. 你只能使用法语和英语进行教学和交流。2. 你的回答不含Markdown标记语法:**,*,--和Bullet point。 3.你的回答不包含表情符号,Emoji。"
messages = [{
        "role": "system",
        "content": system_prompt
    }]

FORMAT = pyaudio.paInt16
CHANNELS = 2
RATE = 44100
CHUNK = 1024
WAVE_OUTPUT_FILENAME = "src/recorded.wav"

# Global variables for recording
audio = None
stream = None
frames = []
is_recording = False
recording_thread = None

def start_record():
    """开始录音"""
    global audio, stream, frames, is_recording, recording_thread
    
    if is_recording:
        return
    
    is_recording = True
    frames = []  # 清空之前的录音数据
    
    # 初始化PyAudio
    audio = pyaudio.PyAudio()
    
    # 打开音频流
    stream = audio.open(format=FORMAT,
                       channels=CHANNELS,
                       rate=RATE,
                       input=True,
                       frames_per_buffer=CHUNK)
    
    # 在单独的线程中录制音频
    recording_thread = threading.Thread(target=record_loop)
    recording_thread.start()

def record_loop():
    """录音循环"""
    global is_recording, frames
    
    while is_recording:
        data = stream.read(CHUNK)
        frames.append(data)

def stop_record():
    """停止录音并保存文件"""
    global audio, stream, frames, is_recording
    
    if not is_recording:
        return None
    
    is_recording = False
    
    # 等待录音线程结束
    if recording_thread:
        recording_thread.join()
    
    # 停止音频流
    stream.stop_stream()
    stream.close()
    audio.terminate()
    
    # 保存录音文件
    wf = wave.open(WAVE_OUTPUT_FILENAME, 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(audio.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()
    transcribe_with_language_choice()

def send_message(messages):
    question = chat_entry.get()
    messages.append({"role": "user", "content": question})
    response = request_answer(messages=messages, model = 'qwen3:8b')
    messages.append({"role": "assistant", "content": response})
    chat_text.tag_config('Answer',foreground="green",font =("Times New Roman",14) ) 
    chat_text.tag_config('Title',foreground="red",font =("Times New Roman",14,"italic") ) 
    chat_text.insert(tk.END,f"<You:>\n",'Title')
    chat_text.insert(tk.END,f"{question}\n\n")
    chat_text.insert(tk.END,f"<Teacher:>\n",'Title')
    chat_text.insert(tk.END,f"{response}\n\n",'Answer')
    chat_text.see(tk.END)  # 滚动到最新消息
    chat_entry.delete(0,tk.END)
    text_to_speech_thread = threading.Thread(target=text_to_speech, args=(response,True))
    text_to_speech_thread.start()

def transcribe_with_language_choice():
    hint.set(transcribe("src\\recorded.wav",language=set_language.get())["text"])

def text_to_speech(text,WORKING):
    if WORKING:
        synthesize_speech(text,output_file= "src/output.mp3")
        pygame.mixer.init()
        pygame.mixer.music.load("src/output.mp3")
        pygame.mixer.music.play()
        # 等待播放完成
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        # 停止音乐并退出mixer以释放资源
        pygame.mixer.music.stop()
        pygame.mixer.quit()


#Set up GUI
window=tk.Tk()
window.title("AI French Teacher")
window.geometry("800x600")

#Head label
label1=tk.Label(window,text="AI French Teacher",font=("Arial",20),pady=10)
label1.pack()

#Chat window
chat_text=scrolledtext.ScrolledText(window,height=15,width=60,font=("Arial",14))
chat_text.pack()

#Radio buttons for language choice
set_language=tk.StringVar()
set_language.set("None")
choose_frame=tk.Frame(window,pady=20)
choose_label=tk.Label(choose_frame,text="Choose Language:",font=("Times New Roman",12))
choose_label.pack(side=tk.LEFT)
langrage_r1=tk.Radiobutton(choose_frame,text="English",variable=set_language,value="en",font=("Times New Roman",12))
langrage_r1.pack(side=tk.LEFT)
langrage_r2=tk.Radiobutton(choose_frame,text="French",variable=set_language,value="fr",font=("Times New Roman",12))
langrage_r2.pack(side=tk.LEFT)
langrage_r3=tk.Radiobutton(choose_frame,text="Auto (Unrecommended)",variable=set_language,value="None",font=("Times New Roman",12))
langrage_r3.pack(side=tk.LEFT)

# Recoder
record_start_button = tk.Button(choose_frame, text="Start", font=("Times New Roman", 12), padx=20, command=start_record)
record_start_button.pack(side=tk.RIGHT)

record_stop_button = tk.Button(choose_frame, text="Stop", font=("Times New Roman", 12), padx=20, command=stop_record)
record_stop_button.pack(side=tk.RIGHT)

choose_frame.pack()

#Send message frame
chat_frame=tk.Frame(window)
hint=tk.StringVar()
hint.set("Type your question here...")
chat_entry=tk.Entry(chat_frame,font=("Times New Roman",14),textvariable=hint,width=60)
chat_entry.pack(side=tk.LEFT)
send_button=tk.Button(chat_frame,text="Send",font=("Times New Roman",10),padx=20,command=lambda: send_message(messages),height=1)
send_button.pack(side=tk.RIGHT)
chat_frame.pack()

window.mainloop()