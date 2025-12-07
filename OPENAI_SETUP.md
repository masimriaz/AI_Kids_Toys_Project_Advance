# 🤖 OpenAI Chatbot Setup Guide

## Step 1: Get Your OpenAI API Key

1. **Sign up for OpenAI:**
   - Go to https://platform.openai.com/signup
   - Create an account (or sign in if you have one)

2. **Get API Key:**
   - Visit https://platform.openai.com/api-keys
   - Click "Create new secret key"
   - Give it a name (e.g., "AI Kids Toys Chatbot")
   - Copy the key (starts with `sk-...`)
   - **IMPORTANT:** Save it immediately - you won't see it again!

3. **Add Credits (if needed):**
   - Go to https://platform.openai.com/account/billing
   - Add payment method
   - Start with $5-10 for testing

## Step 2: Install Required Package

```bash
cd AI_Kids_Toys_Project_Advance
pip install openai
```

## Step 3: Set Up Environment Variable

### Option A: Windows (Command Prompt)
```cmd
set OPENAI_API_KEY=sk-your-actual-key-here
python app.py
```

### Option B: Windows (PowerShell)
```powershell
$env:OPENAI_API_KEY="sk-your-actual-key-here"
python app.py
```

### Option C: Create .env file (Recommended)
1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your key:
   ```
   OPENAI_API_KEY=sk-your-actual-key-here
   ```

3. Install python-dotenv:
   ```bash
   pip install python-dotenv
   ```

4. Update app.py to load .env:
   ```python
   from dotenv import load_dotenv
   load_dotenv()
   ```

## Step 4: Run the Application

```bash
python app.py
```

You should see:
```
🚀 Starting AI Kids Toys Advanced Website...
📱 Open your browser and go to: http://localhost:5000
🛒 Shopping cart feature enabled!
🤖 OpenAI chatbot enabled!
```

## Step 5: Test the Chatbot

1. Open http://localhost:5000
2. Click "Chat with AI" button
3. Try these questions:
   - "What toys do you have for 8 year olds?"
   - "I need a robot toy under $50"
   - "Tell me about the AI Learning Tablet"
   - "What's the best toy for learning coding?"

## Features

✅ **Smart Product Recommendations** - AI understands context and recommends based on age, price, interests
✅ **Product Knowledge** - Knows all product details (price, age, features)
✅ **Natural Conversations** - Understands natural language questions
✅ **Fallback System** - If OpenAI fails, uses keyword-based responses

## Troubleshooting

**Error: "OpenAI API key not found"**
- Make sure environment variable is set
- Check spelling: `OPENAI_API_KEY`
- Restart terminal after setting variable

**Error: "Incorrect API key"**
- Verify key starts with `sk-`
- Check for extra spaces
- Generate new key if needed

**Error: "Rate limit exceeded"**
- You've used your free credits
- Add payment method at https://platform.openai.com/account/billing

## Cost Estimate

- GPT-3.5-turbo: ~$0.002 per conversation
- 1000 conversations ≈ $2
- Very affordable for learning projects!

## Security Tips

⚠️ **NEVER commit .env file to GitHub**
⚠️ **NEVER share your API key publicly**
⚠️ **Add .env to .gitignore**
✅ **Use environment variables**
✅ **Rotate keys if exposed**
