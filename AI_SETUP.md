# AI-Powered Expense Tracker - Setup Guide

## 🚀 New Features Added

### 1. **AI Receipt Processing** 📸
- Upload receipt images (JPG, PNG, PDF)
- AI automatically extracts:
  - Total amount
  - Merchant name
  - Suggested category
- Saves receipt for records

### 2. **Rich Dashboard** 📊
- Monthly spending overview
- Weekly trend visualization
- Category breakdown with icons
- AI vs Manual expense tracking

### 3. **AI Financial Insights** 🤖
- Monthly spending analysis
- Next month predictions
- Personalized savings recommendations
- Historical insights tracking

## 📦 Installation

### 1. Install Dependencies
```bash
cd expense-tracker
pip install -r requirements.txt
```

### 2. Get OpenAI API Key
1. Go to https://platform.openai.com/api-keys
2. Create new API key
3. Copy the key

### 3. Configure Environment
Edit `.env` file:
```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 4. Create Upload Directory
```bash
mkdir static
mkdir static/uploads
```

### 5. Initialize Database
```bash
python app.py
```
This will create the new tables (Expense with receipt fields, MonthlySummary)

## 🎯 Usage

### Upload Receipt
1. Click "📸 Upload Receipt"
2. Select receipt image
3. AI processes and adds expense automatically

### View AI Insights
1. Click "🤖 AI Insights"
2. Click "Generate AI Insights" button
3. View:
   - Spending analysis
   - Next month prediction
   - Savings recommendations

### Dashboard Features
- **Weekly Trend**: Visual bar chart of last 4 weeks
- **Category Cards**: Icon-based breakdown
- **AI Badge**: Shows which expenses were AI-categorized

## 💰 Cost Estimate

OpenAI API costs (approximate):
- Receipt processing: ~$0.01 per receipt (GPT-4o-mini with vision)
- Monthly insights: ~$0.005 per generation
- Estimated monthly cost: $2-5 for moderate use

## 🔧 Troubleshooting

### "No module named 'openai'"
```bash
pip install openai python-dotenv Pillow
```

### "Invalid API key"
- Check `.env` file has correct key
- Ensure no spaces around `=`
- Key should start with `sk-`

### Receipt processing fails
- Ensure image is clear and readable
- Check file size < 16MB
- Supported formats: JPG, PNG, PDF

### AI insights not generating
- Need at least 1 expense in current month
- Check OpenAI API key is valid
- Check internet connection

## 🎨 Customization

### Change Categories
Edit in `add_expense.html` and `upload_receipt.html`:
```html
<option value="YourCategory">Your Category</option>
```

### Adjust AI Prompts
Edit in `app.py`:
- `analyze_receipt()` - Receipt processing prompt
- `generate_monthly_insights()` - Insights generation prompt

### Modify Dashboard Stats
Edit `dashboard()` route in `app.py` to add more metrics

## 🔐 Security Notes

- Never commit `.env` file to git
- Keep OpenAI API key secret
- Receipts stored locally in `static/uploads/`
- Consider adding file size limits
- Implement rate limiting for production

## 📱 Mobile Optimization

The interface is responsive and works on mobile devices. Users can:
- Take photos of receipts directly
- Upload from camera roll
- View dashboard on phone

## 🚀 Production Deployment

1. Set environment variable on server:
```bash
export OPENAI_API_KEY=your-key
```

2. Use gunicorn:
```bash
gunicorn -w 2 -b 127.0.0.1:5001 app:app
```

3. Configure Cloudflare Tunnel for subdomain
4. Set up automatic monthly insight generation (cron job)

## 📊 Future Enhancements

- [ ] Bank statement CSV import
- [ ] Recurring expense detection
- [ ] Budget alerts
- [ ] Export to Excel/PDF
- [ ] Multi-currency support
- [ ] Shared expenses with family
- [ ] Mobile app
