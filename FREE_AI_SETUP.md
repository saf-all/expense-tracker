# 🆓 FREE AI Setup with Google Gemini

## Why Google Gemini?

✅ **Completely FREE** - No credit card required
✅ **60 requests/minute** - More than enough for personal use
✅ **Vision support** - Can read receipts
✅ **High quality** - Similar to GPT-4
✅ **No usage limits** - Free tier is generous

## 🚀 Quick Setup (2 minutes)

### Step 1: Get FREE API Key

1. Go to: **https://makersuite.google.com/app/apikey**
2. Click "Create API Key"
3. Select "Create API key in new project"
4. Copy your API key (starts with `AIza...`)

### Step 2: Configure

Edit `.env` file:
```
GEMINI_API_KEY=AIzaSy...your-actual-key-here
```

### Step 3: Install & Run

```bash
pip install -r requirements.txt
python app.py
```

That's it! 🎉

## 💰 Cost Comparison

| Service | Free Tier | Receipt Scan | Monthly Insights | Est. Monthly Cost |
|---------|-----------|--------------|------------------|-------------------|
| **Google Gemini** | ✅ FREE | FREE | FREE | **$0** |
| OpenAI GPT-4o-mini | $5 credit | $0.01 | $0.005 | $2-5 |
| Anthropic Claude | Limited | $0.015 | $0.008 | $3-7 |

## 🎯 What Works

✅ Receipt scanning (with image)
✅ Automatic categorization
✅ Monthly insights generation
✅ Spending predictions
✅ Savings recommendations
✅ All dashboard features

## 📊 Rate Limits

**Free Tier:**
- 60 requests per minute
- 1,500 requests per day
- Unlimited for personal use

**Your Usage:**
- ~1 request per receipt
- ~1 request per insight generation
- **Plenty for personal finance tracking!**

## 🔧 Troubleshooting

### "Invalid API key"
- Check `.env` file has correct key
- Key should start with `AIza`
- No spaces around `=`

### "Quota exceeded"
- Wait 1 minute (60 req/min limit)
- Unlikely for personal use

### "Module not found"
```bash
pip install google-generativeai python-dotenv Pillow
```

## 🆚 Alternative Free Options

### 1. Groq (Text Only - No Vision)
- **Free**: Unlimited with rate limits
- **Speed**: Very fast
- **Use for**: Insights only (not receipts)
- **API**: https://console.groq.com

### 2. Hugging Face
- **Free**: Yes
- **Models**: Many options
- **Quality**: Varies
- **API**: https://huggingface.co/inference-api

### 3. Ollama (Local - Completely Free)
- **Free**: 100% free, runs locally
- **Privacy**: Data never leaves your computer
- **Speed**: Depends on your hardware
- **Setup**: More complex

## 🎁 Bonus: Gemini Advantages

1. **No Credit Card** - Just sign up with Google account
2. **Generous Limits** - 60/min is plenty
3. **Vision Support** - Can read receipts
4. **Fast Response** - Usually < 3 seconds
5. **High Quality** - Comparable to GPT-4

## 📱 Mobile Friendly

Works great on mobile:
- Take photo of receipt
- Upload directly
- AI processes instantly
- All features work

## 🚀 Production Ready

For deployment:
```bash
# Set environment variable
export GEMINI_API_KEY=your-key

# Run with gunicorn
gunicorn -w 2 -b 127.0.0.1:5001 app:app
```

## 🎉 You're All Set!

Your expense tracker now has:
- ✅ FREE AI receipt scanning
- ✅ FREE monthly insights
- ✅ FREE spending predictions
- ✅ No usage costs!

**Total Cost: $0/month** 🎊

---

**Get your FREE API key now:**
👉 https://makersuite.google.com/app/apikey
