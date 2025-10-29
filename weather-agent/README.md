# Weather Agent

This is a simple "smart agent" built with Python, Google Cloud Vertex AI (Gemini), and the OpenWeatherMap API.

This project was built to demonstrate the fundamentals of designing an AI agent, including:

* **Prompt Engineering:** Using an LLM (Gemini) to reliably classify user intent.
* **Multi-API Calls:** Using the LLM's output to call a second, non-LLM API (OpenWeatherMap).
* **Data Orchestration:** Taking the raw data from the weather API and making a *third* API call to the LLM to summarize the data into a natural, human-readable sentence.

## ✨ Features

* **Intent Classification:** Understands if a user is asking for the weather or just making small talk.
* **Data Fetching:** Calls the OpenWeatherMap API to get live weather data for any specified city.
* **Natural Language Summarization:** Uses Gemini 2.5 Flash to turn raw JSON data into a friendly, one-sentence summary.

## 🛠️ Tech Stack

* **Python**
* **Google Cloud:**
    * Vertex AI API (Gemini 2.5 Flash)
    * `google-cloud-aiplatform` library
    * `gcloud` CLI for authentication
* **OpenWeatherMap API**
* **Python Libraries:**
    * `requests` (for calling the weather API)
    * `python-dotenv` (for environment variable management)

## 🚀 Setup and Installation

Follow these steps to run the project on your local machine.

### 1. Prerequisites

* You must have [Python 3.8+](https://www.python.org/downloads/) installed.
* You must have the [Google Cloud CLI](https://cloud.google.com/sdk/docs/install) installed.


### 2. Create a Virtual Environment

It is highly recommended to use a virtual environment.

```bash
# Create the environment
python -m venv .venv

# Activate the environment (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Activate the environment (macOS/Linux)
source .venv/bin/activate
```

### 3. Install Dependencies

Install the required Python libraries using the requirements.txt file.

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables (CRITICAL)

This project uses a `.env` file to securely store API keys and configuration. **Never commit your `.env` file to version control.**

1. Copy the example environment file:
   ```bash
   cp .env.example .env
   ```

2. Edit the `.env` file and add your actual values:
   ```env
   # OpenWeatherMap API Configuration
   # Get your API key from: https://openweathermap.org/api
   WEATHER_API_KEY=your_actual_openweathermap_api_key

   # Google Cloud Project Configuration
   # Replace with your actual GCP project details
   PROJECT_ID=your_actual_gcp_project_id
   LOCATION=us-central1
   MODEL_ID=gemini-2.5-flash
   ```

3. **Get your OpenWeatherMap API Key:**
   - Sign up at [OpenWeatherMap](https://openweathermap.org/api)
   - Go to your account and generate a free API key
   - Replace `your_actual_openweathermap_api_key` in the `.env` file

4. **Set your GCP Project ID:**
   - Replace `your_actual_gcp_project_id` with your actual Google Cloud Project ID

### 6. Authenticate with Google Cloud

You must have a GCP project with the **Vertex AI API enabled**.

1. Log in to your GCP account from your terminal:
   ```bash
   gcloud auth application-default login
   ```
2. This will open a browser window. Log in to the Google account associated with your project.
## 🏃 How to Run

Once all dependencies are installed and your `.env` file is set up, simply run the agent from your terminal:

```bash
python agent.py
```

You can change the `user_input` variable inside `agent.py` to test different queries.

```python
# Inside agent.py
def main():
    # Try changing this!
    user_input = "How's the weather in Tokyo?"
    # user_input = "Hi there"
    ...
```

## 📁 Project Structure

```
weather-agent/
├── agent.py                 # Main application file
├── requirements.txt         # Python dependencies
├── .env                     # Environment variables (not in git)
├── .env.example            # Template for environment variables
├── .gitignore              # Git ignore file
├── README.md               # This file
└── .venv/                  # Virtual environment (not in git)
```

## 🔒 Security Notes

- The `.env` file contains sensitive information and is automatically ignored by git
- Never commit your actual API keys to version control
- Use the `.env.example` file as a template for other developers
- Always use environment variables for sensitive configuration

## 🐛 Troubleshooting

**Error: "Invalid API Key"**
- Check that your OpenWeatherMap API key is correctly set in the `.env` file
- Ensure there are no extra spaces or quotes around your API key

**Error: "google.auth.exceptions.DefaultCredentialsError"**
- Run `gcloud auth application-default login` to authenticate with Google Cloud
- Ensure your GCP project has the Vertex AI API enabled

**Error: "City not found"**
- The OpenWeatherMap API might not recognize the city name
- Try using a more common city name or check the spelling