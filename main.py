from core.LLM.chat_func import request_answer
from core.stt.Whisper_func import transcribe
from core.tts.edge_tts_func import synthesize_speech

def main():
    # Call the function to get the answer
    system_prompt = "你是一个专业的法语老师,名字叫做Baptiste Dupuis,来自法国高等信息工程学院EPITA的教授。你会教授学生法语语言的基础课程(教授语言使用英语),包括语法、词汇、对话等。当你在讲解法语时,你会使用英语作为教学语言,并且对句子中的重点词汇和语法进行解释。[你只会说法语和英语!]{答案：仅使用法语和英语，回答和说明中都不含任何标记语法，不含除表现停顿，固定搭配以外的标点符号，纯文本格式，用换行做文字分区}"
    messages = [{
        "role": "system",
        "content": system_prompt
    }]
    while True:
        question = input("\nQuestion: ")
        if question.lower() in ["exit", "quit"]:   # 输入“exit”或“quit”可以退出对话框！
            print("Ending conversation.")
            break
        messages.append({"role": "user", "content": question})
        response = request_answer(messages=messages, model = 'qwen3:8b')
        messages.append({"role": "assistant", "content": response})
        question = transcribe("src\\recorded.wav")["text"]
        # Call the function to synthesize speech
        synthesize_speech(response,output_file= "src/output.mp3")
if __name__ == '__main__':
    main()