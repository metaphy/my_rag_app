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
  "max_output_tokens": 8192,
}

# Initialize the Generative Model
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=generation_config,
)

# Your prompt to the model
prompt = "In one paragraph, explain the theory of relativity in simple terms."

print(f"Sending prompt: '{prompt}'\n")

# Generate content
try:
    response = model.generate_content(prompt)
    
    # Print the response text
    print("--- Gemini's Response ---")
    print(response.text)
    print("-------------------------")

except Exception as e:
    print(f"An error occurred: {e}")