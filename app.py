from flask import Flask, render_template, request, jsonify
from collections import defaultdict
import requests
import re
import os
import torch
from langchain_community.llms import HuggingFacePipeline
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

app = Flask(__name__)

# Load your Hugging Face model
model_name = "google/flan-t5-xl"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained( # Updated model type
    model_name,
    device_map="cpu",
    torch_dtype=torch.float16  
)

pipe = pipeline(
    "text2text-generation",
    model=model,
    tokenizer=tokenizer,
    max_new_tokens=256,
    do_sample=True,
    temperature=0.7,
    top_k=50
)

llm = HuggingFacePipeline(pipeline=pipe)

# Memory setup
user_memory = defaultdict(lambda: ConversationBufferMemory())

# Chatbot modes
MODES = {
    "casual": "Talk like a friendly buddy.",
    "formal": "Respond politely and professionally.",
    "tech": "Act as a tech support assistant.",
    "emotional": "Respond gently and supportively, like an emotional wellness coach."
}

# Weather API
def get_weather(city):
    try:
        url = f"https://wttr.in/{city}?format=%t"
        response = requests.get(url)
        return f"The current temperature in {city} is {response.text.strip()}."
    except Exception:
        return "Sorry, I couldn't fetch the weather right now."

# Extract city name from message
def extract_city_from_message(message):
    try:
        query = re.sub(r'[^a-zA-Z\s]', '', message)
        url = f"https://nominatim.openstreetmap.org/search?format=json&q={query}"
        headers = {"User-Agent": "chatbot/1.0"}
        res = requests.get(url, headers=headers).json()
        if res:
            return res[0]["display_name"].split(",")[0]
        else:
            return None
    except Exception:
        return None

@app.route("/", methods=["GET", "POST"])
def chat():
    if request.method == "POST":
        data = request.get_json()
        print(data)
        user_id = data.get("user_id", "default")
        msg = data["message"]
        mode = data.get("mode", "casual")

        memory = user_memory[user_id]

        # Weather check
        if "weather" in msg.lower():
            city = extract_city_from_message(msg)
            if city:
                reply = get_weather(city)
            else:
                reply = "Sorry, I couldn't find the city you're asking about."
        else:
            # Build dynamic prompt
            system_prompt = MODES.get(mode, "") + "\nThis is a conversation between a user and an AI assistant."

            prompt = PromptTemplate(
                input_variables=["history", "input"],
                template=f"{system_prompt}\n\n{{history}}\nHuman: {{input}}\nAI:"
            )

            conversation = LLMChain(llm=llm, prompt=prompt, memory=memory, verbose=False)
            reply = conversation.run(input=msg)
        print(f"Generated reply: {reply}")
        return jsonify({"response": reply})
    else:
        return render_template("conversation_panel.html")

if __name__ == "__main__":
    import os
    os.environ['FLASK_ENV'] = 'development'
    app.run(debug=True, use_reloader=False)
