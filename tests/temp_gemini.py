import google.generativeai as genai
import os

# It's recommended to set your API key as an environment variable
# for security. You can also pass it directly as a string.
# For example: genai.configure(api_key="YOUR_API_KEY")
try:
    genai.configure(api_key=os.environ["GEMINI_API_KEY"])
except KeyError:
    print("Error: The GEMINI_API_KEY environment variable is not set.")
    print("Please set it to your Google AI Studio API key.")
    exit()

# Configuration for the model
generation_config = {
  "temperature": 1,
  "top_p": 0.95,
  "top_k": 64,
  "max_output_tokens": 8192 * 16,
}

# Initialize the Generative Model
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=generation_config,
)

# Your prompt to the model
prompt = """你是医学专家的研究助理。你需要基于用户提供的HCP学术信息，使用3到4句中文，总结其主要研究方向。提供给你的内容如下："""

with open ('/Users/peter/workspace2/deepexpert/src/test/resources/s50.csv', encoding='utf-8') as fr:
    for line in fr:  
        prompt = prompt + line.strip() + "\n" 


print(f"Sending prompt: '{prompt}'\n")

# try:
#     response = model.generate_content(prompt) 
#     print("--- Gemini's Response ---")
#     print(response.text) 

# except Exception as e:
#     print(f"An error occurred: {e}")