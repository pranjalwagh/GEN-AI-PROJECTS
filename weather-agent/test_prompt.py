import vertexai
from vertexai.generative_models import GenerativeModel

# --- Configuration ---
# Your Project ID should go here
PROJECT_ID = "ai-review-assistant-476016" 
LOCATION = "us-central1"
MODEL_ID = "gemini-1.5-flash-001" # The working model
# --- End Configuration ---

# Initialize Vertex AI
vertexai.init(project=PROJECT_ID, location=LOCATION)
model = GenerativeModel(MODEL_ID)

# --- THIS IS YOUR PROMPT ---
system_prompt = """
You are a weather bot classifier. Your job is to determine if the user
is asking for the weather.

- If they ask for the weather, respond with ONLY the city name.
- If they are not asking for the weather, respond with the single word: CHAT
- Do not say anything else or add any extra text.
"""

# --- THIS IS THE USER'S INPUT ---
# Try changing this!
# user_input = "What's the weather like in Berlin today?"
user_input = "How are you doing?"

prompt_with_context = f"""
{system_prompt}

User Request: "{user_input}"
"""

print("--- Sending Prompt to Gemini ---")
print(prompt_with_context)

# This is the actual "API Call"
response = model.generate_content(prompt_with_context)

# This is the "Response"
print("\n--- Got Response from Gemini ---")
print(response.text.strip())