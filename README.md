# Expense Tracker Subdomain Setup

## Structure Created
```
expense-tracker/
├── app.py              # Flask application
├── templates/
│   ├── base.html       # Base template
│   ├── dashboard.html  # Main dashboard
│   ├── add_expense.html
│   └── login.html
└── static/             # For future CSS/JS
```

## Features
- ✅ Add/Delete expenses
- ✅ Category tracking
- ✅ Total & percentage breakdown
- ✅ Shared authentication with main site
- ✅ User-specific expenses

## Setup Instructions

### 1. Test Locally
```bash
cd expense-tracker
python app.py
```
Visit: http://localhost:5001

### 2. Configure Cloudflare Tunnel for Subdomain

Add to your cloudflared config:
```yaml
tunnel: <your-tunnel-id>
credentials-file: /path/to/credentials.json

ingress:
  # Main site
  - hostname: safalpanta.com
    service: http://localhost:5000
  
  # Expense tracker subdomain
  - hostname: expense.safalpanta.com
    service: http://localhost:5001
  
  - service: http_status:404
```

### 3. DNS Configuration (Cloudflare Dashboard)
1. Go to DNS settings
2. Add CNAME record:
   - Name: `expense`
   - Target: `<your-tunnel-id>.cfargotunnel.com`
   - Proxy status: Proxied (orange cloud)

### 4. Production Deployment

Create systemd service for expense tracker:

**File: `/etc/systemd/system/expense-tracker.service`**
```ini
[Unit]
Description=Expense Tracker Flask App
After=network.target

[Service]
User=pi
WorkingDirectory=/home/pi/personal-website/expense-tracker
Environment="PATH=/home/pi/personal-website/venv-windwos/bin"
ExecStart=/home/pi/personal-website/venv-windwos/bin/gunicorn -w 2 -b 127.0.0.1:5001 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

Enable and start:
```bash
sudo systemctl enable expense-tracker
sudo systemctl start expense-tracker
sudo systemctl status expense-tracker
```

### 5. Alternative: Single App with Subdomain Routing

If you prefer keeping everything in one app, modify main `app.py`:

```python
app.config['SERVER_NAME'] = 'safalpanta.com'

# Create blueprint for expense tracker
from flask import Blueprint
expense_bp = Blueprint('expense', __name__, subdomain='expense')

@expense_bp.route('/')
@login_required
def dashboard():
    # expense logic here
    pass

app.register_blueprint(expense_bp)
```

## Database
- Shares same SQLite database (`instance/site.db`)
- New `expense` table created automatically
- User authentication shared with main site

## Security Notes
- Uses same SECRET_KEY as main app
- Login required for all expense routes
- User can only see/delete their own expenses
- Consider moving SECRET_KEY to environment variable

## Future Enhancements
- Monthly/yearly reports
- Budget limits & alerts
- Export to CSV
- Charts/graphs
- Recurring expenses
- Multiple currencies
