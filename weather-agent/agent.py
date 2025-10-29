import vertexai
from vertexai.generative_models import GenerativeModel
import requests  # Used to call web APIs
import json      # Used to handle data from APIs
import os        # Used to read environment variables
from dotenv import load_dotenv  # Used to load .env file

# Load environment variables from .env file
load_dotenv()

# --- Configuration ---
# Get configuration from environment variables
PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION")
MODEL_ID = os.getenv("MODEL_ID")
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")
# --- End Configuration ---

# Initialize Vertex AI
vertexai.init(project=PROJECT_ID, location=LOCATION)
model = GenerativeModel(MODEL_ID)

def get_weather(city):
    """
    Calls OpenWeatherMap to get raw weather data.
    """
    print(f"--- Calling OpenWeatherMap API for {city} ---")
    
    # Reads the API key from environment variables
    api_key = WEATHER_API_KEY
    
    # This is the "menu item" for OpenWeatherMap
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    
    try:
        response = requests.get(url)
        response.raise_for_status() # Raise error if call failed
        data = response.json()
        return data
        
    except requests.exceptions.HTTPError as err:
        if response.status_code == 404:
            print(f"Error: City not found: {city}")
        elif response.status_code == 401:
            print(f"Error: Invalid API Key. Check your config.py file.")
        else:
            print(f"HTTP Error: {err}")
        return None
    except Exception as err:
        print(f"Other Error: {err}")
        return None

def summarize_weather(weather_data):
    """
    Sends the raw OpenWeatherMap data to Gemini to get a nice summary.
    """
    print("--- Calling Gemini API for summarization ---")
    
    data_string = json.dumps(weather_data)

    summarizer_prompt = f"""
    Here is the raw weather data for a city from OpenWeatherMap:
    {data_string}

    The 'temp' is in Celsius.
    Please provide a friendly, 1-sentence summary for a user.
    Example: 'It's currently 15.4°C with broken clouds in Tokyo.'
    """
    
    response = model.generate_content(summarizer_prompt)
    return response.text.strip()

def classify_intent(user_input):
    """
    Calls the Gemini API to classify the user's intent.
    """
    print("--- Calling Gemini API for classification ---")
    system_prompt = """
    You are a weather bot classifier. Your job is to determine if the user
    is asking for the weather.
    - If they ask for the weather, respond with ONLY the city name.
    - If they are not asking for the weather, respond with the single word: CHAT
    - Do not say anything else or add any extra text.
    """
    
    prompt_with_context = f"{system_prompt}\nUser Request: \"{user_input}\""
    
    response = model.generate_content(prompt_with_context)
    return response.text.strip()

# --- THIS IS THE MAIN "AGENT" LOGIC ---
def main():
    # 1. Get User Input (Try changing this!)
    user_input = "How's the weather in Tokyo?"
    # user_input = "Hi there"
    
    print(f"User: {user_input}\n")
    
    # 2. Call Classifier (LLM Call #1)
    intent = classify_intent(user_input)
    
    print(f"LLM Classifier Output: {intent}\n")

    # 3. Agent makes a decision
    if intent == "CHAT":
        # Action 1: Handle small talk
        print("Agent Action: 'Hello! I am just a simple weather bot.'")
    else:
        # Action 2: Handle weather request
        city = intent # The "intent" is the city name!
        
        # 3a. Call Weather API (External Tool Call)
        raw_data = get_weather(city)
        
        if raw_data:
            # 3b. Call Summarizer (LLM Call #2)
            summary = summarize_weather(raw_data)
            print(f"\nAgent Action: {summary}")

# This just tells Python to run the "main" function
if __name__ == "__main__":
    main()