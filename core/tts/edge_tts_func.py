import asyncio
import edge_tts
import os

async def text_to_speech(text, voice, output_file="output.mp3"):
    """
    使用Edge TTS将文本转换为语音
    
    Args:
        text (str): 要转换的文本
        voice (str): 语音类型
        output_file (str): 输出音频文件路径
    
    Returns:
        str: 输出文件路径
    """
    # 创建输出目录（如果不存在）
    output_dir = os.path.dirname(output_file)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # 使用edge-tts生成语音
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(output_file)
    
    return output_file

def synthesize_speech(text, voice="fr-FR-ClaudeNeural", output_file="output.mp3"):
    """
    同步方式调用文本转语音功能
    
    Args:
        text (str): 要转换的文本
        voice (str): 语音类型
        output_file (str): 输出音频文件路径
    
    Returns:
        str: 输出文件路径
    """
    return asyncio.run(text_to_speech(text, voice, output_file))

if __name__ == "__main__":
    test_text = "Bonjour, je suis professeur de français. Comment allez-vous?"
    try:
        output_path = synthesize_speech(test_text,output_file= "output/french_test.mp3")
        print(f"\nSpeech synthesized successfully! Output saved to: {output_path}")
        print("Test completed.")
    except Exception as e:
        print(f"Error during TTS synthesis: {e}")