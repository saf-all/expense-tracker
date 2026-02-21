import os
import json
import base64
import requests
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_required, current_user, login_user, logout_user
from datetime import datetime, timedelta
from werkzeug.security import check_password_hash
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
from PIL import Image
import io

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'safal_secret_key_123'
base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(base_dir, "instance", "site.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'pdf'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# Template filter for JSON parsing
@app.template_filter('from_json')
def from_json_filter(value):
    try:
        return json.loads(value) if value else []
    except:
        return []

# User model (shared with main app)
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(150), nullable=False)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# AI Helper Functions
def analyze_receipt(image_path):
    """Extract expense data from receipt using OpenRouter"""
    try:
        # Convert image to base64
        with open(image_path, 'rb') as image_file:
            image_data = base64.b64encode(image_file.read()).decode('utf-8')
        
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
                "Content-Type": "application/json"
            },
            json={
                "model": "arcee-ai/trinity-large-preview:free",
                "messages": [
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "Extract total amount, merchant name, and category (Food, Transportation, Entertainment, Shopping, Bills, Healthcare, Other) from this receipt. Return ONLY JSON: {\"amount\": float, \"description\": string, \"category\": string}"},
                            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}
                        ]
                    }
                ]
            }
        )
        
        result = response.json()
        content = result['choices'][0]['message']['content']
        
        # Parse JSON from response
        if content.startswith('```'):
            content = content.split('\n', 1)[1].rsplit('\n', 1)[0]
        if content.startswith('json'):
            content = content[4:].strip()
        
        return json.loads(content)
    except Exception as e:
        print(f"Error analyzing receipt: {e}")
        return None

def generate_monthly_insights(user_id, month, year):
    """Generate AI insights for monthly spending using OpenRouter"""
    try:
        # Get expenses for the month
        start_date = datetime(year, month, 1)
        if month == 12:
            end_date = datetime(year + 1, 1, 1)
        else:
            end_date = datetime(year, month + 1, 1)
        
        expenses = Expense.query.filter(
            Expense.user_id == user_id,
            Expense.date >= start_date,
            Expense.date < end_date
        ).all()
        
        if not expenses:
            return None
        
        # Prepare data for AI
        total = sum(e.amount for e in expenses)
        categories = {}
        for e in expenses:
            categories[e.category] = categories.get(e.category, 0) + e.amount
        
        # Get previous months for comparison
        prev_expenses = Expense.query.filter(
            Expense.user_id == user_id,
            Expense.date < start_date
        ).all()
        
        prev_total = sum(e.amount for e in prev_expenses[-30:]) if prev_expenses else 0
        
        prompt = f"""Analyze this monthly spending:
Current: ${total:.2f}
Categories: {json.dumps({k: f'${v:.2f}' for k, v in categories.items()})}
Previous: ${prev_total:.2f}

Return ONLY JSON:
{{
  "insights": "2-3 sentence analysis",
  "predictions": "next month prediction",
  "recommendations": ["tip1", "tip2", "tip3"]
}}"""
        
        response = requests.post(
            url="https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
                "Content-Type": "application/json"
            },
            json={
                "model": "arcee-ai/trinity-large-preview:free",
                "messages": [{"role": "user", "content": prompt}]
            }
        )
        
        result = response.json()
        content = result['choices'][0]['message']['content']
        
        # Parse JSON from response
        if content.startswith('```'):
            content = content.split('\n', 1)[1].rsplit('\n', 1)[0]
        if content.startswith('json'):
            content = content[4:].strip()
        
        return json.loads(content)
    except Exception as e:
        print(f"Error generating insights: {e}")
        return None

# Expense Model
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(200))
    date = db.Column(db.DateTime, default=datetime.utcnow)
    receipt_filename = db.Column(db.String(200))
    ai_categorized = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Monthly Summary Model
class MonthlySummary(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, nullable=False)
    month = db.Column(db.Integer, nullable=False)
    year = db.Column(db.Integer, nullable=False)
    total_spent = db.Column(db.Float, nullable=False)
    ai_insights = db.Column(db.Text)
    predictions = db.Column(db.Text)
    recommendations = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Routes
@app.route('/')
@login_required
def dashboard():
    # Get current month expenses
    now = datetime.now()
    expenses = Expense.query.filter_by(user_id=current_user.id).order_by(Expense.date.desc()).all()
    
    # Current month stats
    month_start = datetime(now.year, now.month, 1)
    month_expenses = [e for e in expenses if e.date >= month_start]
    month_total = sum(e.amount for e in month_expenses)
    
    # Category breakdown
    categories = {}
    for e in month_expenses:
        categories[e.category] = categories.get(e.category, 0) + e.amount
    
    # Get or generate monthly summary
    summary = MonthlySummary.query.filter_by(
        user_id=current_user.id,
        month=now.month,
        year=now.year
    ).first()
    
    # Weekly trend (last 4 weeks)
    weeks = []
    for i in range(4):
        week_start = now - timedelta(days=(i+1)*7)
        week_end = now - timedelta(days=i*7)
        week_expenses = [e for e in expenses if week_start <= e.date < week_end]
        weeks.insert(0, sum(e.amount for e in week_expenses))
    
    return render_template('dashboard.html', 
                         expenses=month_expenses[:10],
                         total=month_total,
                         categories=categories,
                         summary=summary,
                         weeks=weeks)

@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_expense():
    if request.method == 'POST':
        expense = Expense(
            user_id=current_user.id,
            amount=float(request.form['amount']),
            category=request.form['category'],
            description=request.form.get('description', ''),
            date=datetime.strptime(request.form['date'], '%Y-%m-%d')
        )
        db.session.add(expense)
        db.session.commit()
        flash('Expense added successfully!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('add_expense.html')

@app.route('/upload_receipt', methods=['GET', 'POST'])
@login_required
def upload_receipt():
    if request.method == 'POST':
        if 'receipt' not in request.files:
            flash('No file uploaded', 'error')
            return redirect(request.url)
        
        file = request.files['receipt']
        if file.filename == '':
            flash('No file selected', 'error')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(f"{current_user.id}_{datetime.now().timestamp()}_{file.filename}")
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Analyze receipt with AI
            result = analyze_receipt(filepath)
            
            if result:
                expense = Expense(
                    user_id=current_user.id,
                    amount=result.get('amount', 0),
                    category=result.get('category', 'Other'),
                    description=result.get('description', ''),
                    date=datetime.now(),
                    receipt_filename=filename,
                    ai_categorized=True
                )
                db.session.add(expense)
                db.session.commit()
                flash(f'Receipt processed! Amount: ${result["amount"]:.2f}, Category: {result["category"]}', 'success')
            else:
                flash('Could not process receipt. Please add manually.', 'error')
            
            return redirect(url_for('dashboard'))
    
    return render_template('upload_receipt.html')

@app.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete_expense(id):
    expense = Expense.query.get_or_404(id)
    if expense.user_id != current_user.id:
        flash('Unauthorized', 'error')
        return redirect(url_for('dashboard'))
    db.session.delete(expense)
    db.session.commit()
    flash('Expense deleted', 'success')
    return redirect(url_for('dashboard'))

@app.route('/insights')
@login_required
def insights():
    now = datetime.now()
    
    # Get or create monthly summary
    summary = MonthlySummary.query.filter_by(
        user_id=current_user.id,
        month=now.month,
        year=now.year
    ).first()
    
    if not summary:
        # Generate new insights
        ai_result = generate_monthly_insights(current_user.id, now.month, now.year)
        
        if ai_result:
            month_expenses = Expense.query.filter(
                Expense.user_id == current_user.id,
                Expense.date >= datetime(now.year, now.month, 1)
            ).all()
            
            summary = MonthlySummary(
                user_id=current_user.id,
                month=now.month,
                year=now.year,
                total_spent=sum(e.amount for e in month_expenses),
                ai_insights=ai_result.get('insights', ''),
                predictions=ai_result.get('predictions', ''),
                recommendations=json.dumps(ai_result.get('recommendations', []))
            )
            db.session.add(summary)
            db.session.commit()
    
    # Get all summaries for history
    all_summaries = MonthlySummary.query.filter_by(
        user_id=current_user.id
    ).order_by(MonthlySummary.year.desc(), MonthlySummary.month.desc()).all()
    
    return render_template('insights.html', summary=summary, all_summaries=all_summaries)

@app.route('/generate_insights', methods=['POST'])
@login_required
def generate_insights():
    now = datetime.now()
    ai_result = generate_monthly_insights(current_user.id, now.month, now.year)
    
    if ai_result:
        # Delete old summary if exists
        old_summary = MonthlySummary.query.filter_by(
            user_id=current_user.id,
            month=now.month,
            year=now.year
        ).first()
        if old_summary:
            db.session.delete(old_summary)
        
        month_expenses = Expense.query.filter(
            Expense.user_id == current_user.id,
            Expense.date >= datetime(now.year, now.month, 1)
        ).all()
        
        summary = MonthlySummary(
            user_id=current_user.id,
            month=now.month,
            year=now.year,
            total_spent=sum(e.amount for e in month_expenses),
            ai_insights=ai_result.get('insights', ''),
            predictions=ai_result.get('predictions', ''),
            recommendations=json.dumps(ai_result.get('recommendations', []))
        )
        db.session.add(summary)
        db.session.commit()
        flash('AI insights generated successfully!', 'success')
    else:
        flash('Could not generate insights. Please try again.', 'error')
    
    return redirect(url_for('insights'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid credentials', 'error')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5001)
