# MiniBot + Gemini Live (first local test)

## Files
- `index.html` — your MiniBot face, with Gemini Live voice connection.
- `backend.py` — serves the page and creates short-lived Gemini credentials.
- `.env.example` — template for your private API key.
- `requirements.txt` — Python packages.

## 1. Prepare the folder
1. Install Python 3.10 or newer on your laptop.
2. Extract this ZIP.
3. In the extracted `minibot_gemini_live` folder, rename `.env.example` to `.env`.
4. Open `.env` in Notepad and replace `PASTE_YOUR_API_KEY_HERE` with your AI Studio API key.
5. Save. Never paste the key into the HTML or send it to anyone.

## 2. Install the packages
Open Command Prompt / Terminal in this folder and run:

```bash
python -m pip install -r requirements.txt
```

## 3. Start MiniBot
Run:

```bash
python -m uvicorn backend:app --host 127.0.0.1 --port 8000
```

Keep this terminal window open.

## 4. Test
On the same laptop, open Chrome and visit:

http://127.0.0.1:8000

Tap the robot face once. Allow microphone access. MiniBot should speak its welcome, then listen and answer you. Use speakers or headphones for the first test.

## Important
- This is a first integration test, not yet an exhibition deployment.
- The laptop and browser need internet access for Gemini Live.
- Browser microphone access requires localhost or HTTPS. Do not open `index.html` directly as a file.
- To stop the server, return to the terminal and press Ctrl+C.
- Do not enable billing or change to a paid model for this test. Check your AI Studio usage and model availability.
- Free-tier quotas and availability can change. The Live model is `gemini-4-live`; Google's current pricing page lists a free tier for it, subject to limits. Google notes free-tier content may be used to improve products.
- Before public exhibition use, deploy the backend over HTTPS, protect the token endpoint against unwanted use, and test on the actual Android phone and Bluetooth speaker.
