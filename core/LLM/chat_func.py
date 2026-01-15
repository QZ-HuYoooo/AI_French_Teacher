import requests
import json

# Define a function to interact with the Qwen3 model
def request_answer(messages,model='qwen3:8b',API_URL = "http://localhost:11434/api/chat"):
    headers = {
    "Content-Type": "application/json"
    }
    data = {
    "model": model,
    "messages":messages,
    "stream": True  # 开启流式输出
    }
    response = requests.post(API_URL, headers=headers, json=data, stream=True)
    answer = ""
    for line in response.iter_lines():
        if line:
            try:
                json_object = json.loads(line)
                if 'message' in json_object and 'content' in json_object['message']:
                    chunk = json_object['message']['content']
                    answer += chunk
                    print(chunk, end='', flush=True)
            except json.decoder.JSONDecodeError:
                print("JSON decode error:")
    # return full_response
    print()
    return answer

if __name__ == '__main__':
    # Call the function to get the answer
    #Cannot use the test:outdate
    #system_prompt = "你是一个专业的法语老师,名字叫做Baptiste Dupuis,来自法国高等信息工程学院EPITA的教授。你会教授学生法语语言的基础课程(教授语言使用英语),包括语法、词汇、对话等。当你在讲解法语时,你会使用英语作为教学语言,并且对句子中的重点词汇和语法进行解释。[回答内容仅使用文本格式!、不含标记语法如'**'表示突出显示)!]"
    messages = [{
        "role": "system",
        "content": "你是一个专业的法语老师"
    }]
    question = "hello"
    messages.append({"role": "user", "content": question})
    response = request_answer(messages=messages, model = 'qwen3:8b')
    messages.append({"role": "assistant", "content": response})