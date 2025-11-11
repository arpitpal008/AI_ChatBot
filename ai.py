import google.generativeai as genai
genai.configure(api_key="use your api here")

    model = genai.GenerativeModel("models/gemini-2.5-flash")
    response = model.generate_content(
        f"You are Jarvis, a helpful and polite AI assistant like Tony Stark's Jarvis. "
        f"User said: {command}"
    )
    