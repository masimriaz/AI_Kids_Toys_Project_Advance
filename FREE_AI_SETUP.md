# 🆓 FREE AI Setup Guide for Education

## Option 1: Groq (RECOMMENDED - 100% FREE!)

### Why Groq?
- ✅ **Completely FREE** for developers
- ✅ **Very fast** responses (faster than OpenAI!)
- ✅ **Generous limits** - 30 requests/minute
- ✅ **No credit card required**
- ✅ **Perfect for learning projects**

### Setup Steps:

1. **Get FREE Groq API Key:**
   - Go to https://console.groq.com
   - Sign up with email (FREE, no credit card!)
   - Go to https://console.groq.com/keys
   - Click "Create API Key"
   - Copy the key (starts with `gsk_...`)

2. **Add to .env file:**
   ```
   GROQ_API_KEY=gsk-your-key-here
   ```

3. **Run the app:**
   ```bash
   python app.py
   ```

You'll see: `🤖 AI Chatbot: Groq (FREE)`

**That's it! You now have FREE AI chatbot!** 🎉

---

## Option 2: Hugging Face (FREE but slower)

### Setup:
1. Sign up at https://huggingface.co
2. Get API token: https://huggingface.co/settings/tokens
3. Use their free inference API

---

## Option 3: Google AI Studio (FREE)

### Setup:
1. Go to https://makersuite.google.com/app/apikey
2. Get FREE API key for Gemini
3. 60 requests/minute FREE!

---

## Option 4: Ollama (100% Local & FREE)

### Run AI on your computer:
```bash
# Install Ollama
# Download from: https://ollama.ai

# Run a model
ollama run llama2

# Use in Python
pip install ollama
```

**Pros:** Completely free, private, no internet needed
**Cons:** Requires good computer (8GB+ RAM)

---

## Comparison:

| Provider | Cost | Speed | Limit | Best For |
|----------|------|-------|-------|----------|
| **Groq** | FREE | ⚡ Very Fast | 30/min | **Learning (BEST!)** |
| OpenAI | Paid | Fast | Pay-per-use | Production |
| Hugging Face | FREE | Slow | Limited | Experiments |
| Google AI | FREE | Fast | 60/min | Learning |
| Ollama | FREE | Medium | Unlimited | Privacy |

---

## Current Setup:

Your app now automatically uses:
1. **Groq** if `GROQ_API_KEY` is set (FREE!)
2. **OpenAI** if only `OPENAI_API_KEY` is set (Paid)
3. **Smart Fallback** if neither works

---

## Get Started NOW:

1. Go to https://console.groq.com
2. Sign up (FREE, 30 seconds)
3. Get API key
4. Add to `.env`: `GROQ_API_KEY=gsk-your-key-here`
5. Run: `python app.py`

**Enjoy FREE AI chatbot!** 🚀
