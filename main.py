import pyautogui
import time
import pyperclip
import google.generativeai as genai

# 🔒 Replace this with your Gemini API key
genai.configure(api_key="use your api here")

# ✅ Function to check if last message is from a specific sender
def is_last_message_from_sender(chat_log, sender_name="Saksham Defaulter"):
    messages = chat_log.strip().splitlines()
    if not messages:
        return False
    last_message = messages[-1]
    return sender_name in last_message

# ✅ Step 1: Click on the chat window
pyautogui.click(949, 744)
time.sleep(1)

print("🤖 Gemini Auto-Reply Bot Started... Press Ctrl+C to stop.")

while True:
    time.sleep(2)

    # ✅ Step 2: Select chat area
    pyautogui.moveTo(511, 194)
    pyautogui.dragTo(529, 711, duration=2.0, button='left')


    # ✅ Step 3: Copy selected text
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)
    pyautogui.click(511,194)

    # ✅ Step 4: Retrieve chat from clipboard
    chat_history = pyperclip.paste()
    print("📩 Copied chat:")
    print(chat_history)

    # ✅ Check last message sender
    if is_last_message_from_sender(chat_history):
        print("✅ Last message from Saksham, generating reply...")

        model = genai.GenerativeModel("models/gemini-2.5-flash")

        prompt = (
            "You are Arpit, a coder from India who speaks Hindi . "
            "Analyze the chat history below and respond naturally in Hinglish. "
            "Only return your message — do not include timestamps, names, or brackets like [21:02, 12/6/2024].\n\n"
            f"Chat History:\n{chat_history}"
        )

        response = model.generate_content(prompt)
        reply = response.text.strip()
        pyperclip.copy(reply)

        # ✅ Step 5: Click message box
        pyautogui.click(667, 685)
        time.sleep(1)

        # ✅ Step 6: Paste and send
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        pyautogui.press('enter')

        print(f"💬 Sent reply: {reply}")
    else:
        print("⏳ Waiting for next message...")