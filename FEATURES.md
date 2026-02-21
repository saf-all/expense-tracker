# 🎉 AI-Powered Expense Tracker - Complete!

## ✨ What's Been Added

### 1. **Smart Receipt Upload** 📸
- Upload any receipt (photo or PDF)
- AI extracts amount, merchant, category automatically
- Saves receipt image for records
- Works with GPT-4o-mini Vision API

### 2. **Rich Dashboard** 📊
**Visual Features:**
- 💰 Monthly total spending
- 📈 Weekly trend chart (last 4 weeks)
- 🎯 Category breakdown with icons
- 🤖 AI vs Manual expense badges
- 📊 Average daily spending

**Smart Insights:**
- AI-generated spending analysis
- Next month predictions
- Personalized recommendations

### 3. **AI Insights Page** 🤖
**Monthly Analysis:**
- Key spending patterns
- Prediction for next month
- 3 actionable savings tips
- Historical insights tracking

**Features:**
- One-click insight generation
- Beautiful gradient cards
- Historical summary view

## 🚀 Quick Start

### Step 1: Install Dependencies
```bash
cd expense-tracker
pip install -r requirements.txt
```

### Step 2: Get OpenAI API Key
1. Visit: https://platform.openai.com/api-keys
2. Create new secret key
3. Copy the key (starts with `sk-`)

### Step 3: Configure
Edit `.env` file:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

### Step 4: Run
```bash
python app.py
```
Or double-click `start.bat` on Windows

### Step 5: Access
Open: http://localhost:5001
Login: saf-admin / ImdesireD$27

## 📱 Features Overview

### Navigation
- 📊 Dashboard - Overview & trends
- ➕ Add Expense - Manual entry
- 📸 Upload Receipt - AI processing
- 🤖 AI Insights - Monthly analysis
- 🚪 Logout

### Dashboard Highlights
```
┌─────────────────────────────────────┐
│  💰 This Month    📊 Transactions   │
│     $1,234.56          15           │
└─────────────────────────────────────┘

🤖 AI Insights Preview
Weekly Trend Chart
Category Breakdown (with icons)
Recent Expenses Table
```

### Receipt Processing Flow
```
1. Upload receipt image
2. AI analyzes (5-10 seconds)
3. Extracts: Amount, Merchant, Category
4. Auto-adds to expenses
5. Receipt saved for records
```

### AI Insights Generation
```
1. Click "Generate AI Insights"
2. AI analyzes all expenses
3. Provides:
   - Spending patterns
   - Next month prediction
   - 3 savings recommendations
4. Saves for future reference
```

## 💡 Usage Tips

### For Best Receipt Results:
- ✅ Clear, well-lit photos
- ✅ Total amount visible
- ✅ Merchant name readable
- ✅ Straight, not tilted
- ❌ Avoid blurry images

### For Better AI Insights:
- Add expenses regularly
- Use consistent categories
- Include descriptions
- Generate insights monthly
- Review recommendations

## 💰 Cost Breakdown

**OpenAI API Pricing:**
- Receipt scan: ~$0.01 each
- Monthly insights: ~$0.005 each
- **Estimated: $2-5/month** for regular use

**Free Tier:**
- $5 free credit for new accounts
- ~500 receipts or 1000 insights

## 🎨 Customization

### Add New Categories
Edit `templates/add_expense.html` and `templates/upload_receipt.html`:
```html
<option value="Groceries">Groceries</option>
<option value="Utilities">Utilities</option>
```

### Change AI Behavior
Edit `app.py`:
- `analyze_receipt()` - Receipt processing
- `generate_monthly_insights()` - Insights generation

### Modify Dashboard
Edit `templates/dashboard.html` for layout changes

## 🔐 Security

- ✅ Login required for all features
- ✅ User-specific expenses
- ✅ Receipts stored locally
- ✅ API key in .env (not committed)
- ✅ File upload validation

## 🚀 Deployment to expense.safalpanta.com

### Option 1: Separate Service
```bash
# On Raspberry Pi
cd /home/pi/personal-website/expense-tracker
pip install -r requirements.txt

# Create systemd service
sudo nano /etc/systemd/system/expense-tracker.service
```

Add:
```ini
[Unit]
Description=AI Expense Tracker
After=network.target

[Service]
User=pi
WorkingDirectory=/home/pi/personal-website/expense-tracker
Environment="OPENAI_API_KEY=your-key"
ExecStart=/home/pi/personal-website/venv-windwos/bin/gunicorn -w 2 -b 127.0.0.1:5001 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable expense-tracker
sudo systemctl start expense-tracker
```

### Option 2: Cloudflare Tunnel
Update tunnel config:
```yaml
ingress:
  - hostname: expense.safalpanta.com
    service: http://localhost:5001
  - hostname: safalpanta.com
    service: http://localhost:5000
  - service: http_status:404
```

Add DNS CNAME:
- Name: `expense`
- Target: `<tunnel-id>.cfargotunnel.com`

## 📊 What You Can Track

- 🍔 Food & Dining
- 🚗 Transportation
- 🎬 Entertainment
- 🛍️ Shopping
- 💡 Bills & Utilities
- 🏥 Healthcare
- 📦 Other

## 🎯 Next Steps

1. ✅ Install dependencies
2. ✅ Add OpenAI API key
3. ✅ Test receipt upload
4. ✅ Generate first insights
5. ⏭️ Deploy to subdomain
6. ⏭️ Set up monthly cron job

## 🆘 Troubleshooting

**"Invalid API key"**
- Check .env file format
- No spaces around =
- Key starts with sk-

**"Receipt processing failed"**
- Check image quality
- Ensure file < 16MB
- Try different image

**"No insights generated"**
- Add at least 1 expense
- Check API key valid
- Check internet connection

**"Module not found"**
```bash
pip install -r requirements.txt
```

## 📞 Support

Check `AI_SETUP.md` for detailed setup instructions.

---

**Built with:**
- Flask 3.0.3
- OpenAI GPT-4o-mini
- SQLAlchemy
- Beautiful gradient UI

**Ready to track smarter! 🚀**
