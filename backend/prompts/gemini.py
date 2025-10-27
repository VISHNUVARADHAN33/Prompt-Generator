import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
else:
    print("WARNING: GEMINI_API_KEY not found in environment variables.")

def enhance_prompt_with_gemini(simple_prompt: str) -> str:
    try:
        genai.configure(api_key=GEMINI_API_KEY) 

        model = genai.GenerativeModel('gemini-2.5-pro') 

        instruction = (
            """Transform the following user-provided prompt into a more detailed and effective version.
            Ensure that the enhanced prompt includes clear objectives, context, constraints, and specific requirements to guide the AI in generating a more accurate and relevant response.
            Focus on enhancing clarity, specificity, and comprehensiveness.

            Instructions for AI:
            1. Analyze the user-provided prompt to identify key themes, goals, and any missing elements that could improve understanding.
            2. Expand on the original prompt by adding context that clarifies the situation or background.
            3. Define the desired outcome explicitly, outlining what a successful response should include or achieve.
            4. Identify any constraints or limitations that should be adhered to during the response.
            5. Include any specific requirements such as format, tone, or audience considerations that should be taken into account in the response.

            Output Format:
            - Enhanced Prompt: [Insert detailed enhanced version of the prompt based on the analysis and improvements made.] """
        )
        full_prompt_to_gemini = instruction + simple_prompt

        response = model.generate_content(full_prompt_to_gemini)
        return response.text

    except Exception as e:
        print(f"Error calling Gemini API for prompt '{simple_prompt}': {e}")
        return f"Error enhancing prompt: '{simple_prompt}'. Details: {str(e)}"

