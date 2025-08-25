import google.generativeai as genai
import os

def create_model(): 
    try:
        genai.configure(api_key=os.environ["GEMINI_API_KEY"])
    except KeyError:
        print("Error: The GEMINI_API_KEY environment variable is not set.")
        print("Please set it to your Google AI Studio API key.")
        exit()

    # Configuration for the model
    generation_config = {
        "temperature": 0.7,
        "top_p": 0.95,
        "top_k": 64,
        "max_output_tokens": 8192,
    }

    # Initialize the Generative Model
    model = genai.GenerativeModel(
        model_name="gemini-2.5-flash",
        generation_config=generation_config,
    )

    return model 
 

def get_prompt(question, text_list):
    context = "\n".join([f"[文本{i+1}]: [{text}]" for i, text in enumerate(text_list)])

    return f"""
    你是一个严谨的信息分析员。请根据下面提供的五段原始文本，综合并回答用户的问题。

    请严格遵守以下指令：
    1. 你的回答必须完全依据提供的原始文本。
    2. 在生成答案时，你需要对关键信息进行引用，并在句末使用类似 [来自文本1]、[来自文本3, 文本4] 的格式注明来源。
    3. 综合所有相关信息，形成一个流畅、有逻辑的段落，而不是一个简单的列表。
    4. 如果没有任何一段文本能支持回答，请直接回复：“根据提供的文本，我无法回答这个问题。”

    [原始文本]
    {context}

    [用户的问题]
    [{question}] 
    """ 