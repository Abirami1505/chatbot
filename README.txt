# ChatBOT Application

This is a Flask-based chatbot application that integrates with a Hugging Face model to provide intelligent responses. The chatbot supports multiple conversation modes and can handle user queries related to weather and general conversations.

## Features

- **Multiple Conversation Modes**: The bot can respond in different styles:
    - **Casual**: Friendly, informal tone.
    - **Formal**: Polite and professional tone.
    - **Tech Support**: Technical assistance with a professional touch.
    - **Emotional Support**: Gentle and supportive responses for emotional wellness.
  
- **Weather Query Handling**: The bot can fetch current weather data for a specified city.

- **Persistent Memory**: The chatbot retains information from previous interactions for more natural, ongoing conversations.

- **Easy-to-Use Interface**: A simple web-based interface where users can interact with the bot.

## Installation

Follow these steps to get the chatbot running locally:

1. **Install dependencies**:
    Install all the required Python packages listed in the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```

2. **Set up the Hugging Face model**:
    Download and set up the Hugging Face model (`google/flan-t5-xl`) for text generation. Make sure the `transformers` library is installed and properly configured.

## Running the Application

1. **Start the Flask server**:
    ```bash
    python app.py
    ```

2. **Access the chat interface**:
    Open a browser and go to `http://127.0.0.1:5000/`.

3. **Interact with the bot**:
    - Select the desired conversation mode from the dropdown.
    - Type your message in the input box and press "Enter" or click the send button.
    - The bot will respond according to the selected mode.

## Configuration

You can modify the behavior of the chatbot by changing the **conversation modes**. Each mode influences the tone and style of the bot’s responses:
- **Casual**: Conversational and friendly.
- **Formal**: Professional and courteous.
- **Tech Support**: Offers tech-related help and troubleshooting.
- **Emotional Support**: Provides comforting and supportive replies.

The weather queries feature fetches real-time temperature data from an external weather API using city names extracted from user input.

## Troubleshooting

If you encounter issues, try the following:

- **Ensure all dependencies are installed**: Check that all Python libraries listed in `requirements.txt` are installed.
  
- **Model loading issues**: If the model is not loading correctly, check your internet connection and the compatibility of your hardware with the Hugging Face model (ensure that your environment supports `torch.float16` for model inference).

- **Weather API issues**: If the weather query doesn't return a result, make sure the city name is recognized by the weather service. The service uses `nominatim` to extract city names.


