import os
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, FloatField, IntegerField, SelectField
from wtforms.validators import DataRequired, Email, Length, NumberRange
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import json
from datetime import datetime
import plotly.graph_objs as go
import plotly.utils

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///finwell_new.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Database Models
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Financial profile
    income = db.Column(db.Float)
    age = db.Column(db.Integer)
    dependents = db.Column(db.Integer)
    occupation = db.Column(db.String(50))
    city_tier = db.Column(db.String(20))
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class FinancialRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rent = db.Column(db.Float)
    loan_repayment = db.Column(db.Float)
    insurance = db.Column(db.Float)
    groceries = db.Column(db.Float)
    transport = db.Column(db.Float)
    eating_out = db.Column(db.Float)
    entertainment = db.Column(db.Float)
    utilities = db.Column(db.Float)
    healthcare = db.Column(db.Float)
    education = db.Column(db.Float)
    miscellaneous = db.Column(db.Float)
    desired_savings_percentage = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# Forms
class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Sign In')

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    submit = SubmitField('Sign Up')

class FinancialForm(FlaskForm):
    income = FloatField('Monthly Income', validators=[DataRequired(), NumberRange(min=0)])
    age = IntegerField('Age', validators=[DataRequired(), NumberRange(min=18, max=100)])
    dependents = IntegerField('Number of Dependents', validators=[DataRequired(), NumberRange(min=0, max=10)])
    occupation = SelectField('Occupation', choices=[
        ('Self_Employed', 'Self Employed'),
        ('Professional', 'Professional'),
        ('Student', 'Student'),
        ('Retired', 'Retired')
    ], validators=[DataRequired()])
    city_tier = SelectField('City Tier', choices=[
        ('Tier_1', 'Tier 1'),
        ('Tier_2', 'Tier 2'),
        ('Tier_3', 'Tier 3')
    ], validators=[DataRequired()])
    rent = FloatField('Rent', validators=[NumberRange(min=0)])
    loan_repayment = FloatField('Loan Repayment', validators=[NumberRange(min=0)])
    insurance = FloatField('Insurance', validators=[NumberRange(min=0)])
    groceries = FloatField('Groceries', validators=[NumberRange(min=0)])
    transport = FloatField('Transport', validators=[NumberRange(min=0)])
    eating_out = FloatField('Eating Out', validators=[NumberRange(min=0)])
    entertainment = FloatField('Entertainment', validators=[NumberRange(min=0)])
    utilities = FloatField('Utilities', validators=[NumberRange(min=0)])
    healthcare = FloatField('Healthcare', validators=[NumberRange(min=0)])
    education = FloatField('Education', validators=[NumberRange(min=0)])
    miscellaneous = FloatField('Miscellaneous', validators=[NumberRange(min=0)])
    desired_savings_percentage = FloatField('Desired Savings %', validators=[NumberRange(min=0, max=100)])
    submit = SubmitField('Save Financial Profile')

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ML Model Class
class FinWellMLModel:
    def __init__(self):
        self.savings_model = None
        self.spending_model = None
        self.label_encoders = {}
        self.is_trained = False
        
    def load_data(self, file_path):
        """Load and preprocess the dataset"""
        df = pd.read_csv(file_path)
        
        # Handle missing values
        df = df.fillna(0)
        
        # Encode categorical variables
        categorical_columns = ['Occupation', 'City_Tier']
        for col in categorical_columns:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col])
            self.label_encoders[col] = le
            
        return df
    
    def train_models(self, df):
        """Train ML models for savings prediction and spending analysis"""
        # Features for savings prediction
        feature_columns = ['Income', 'Age', 'Dependents', 'Occupation', 'City_Tier',
                         'Rent', 'Loan_Repayment', 'Insurance', 'Groceries', 'Transport',
                         'Eating_Out', 'Entertainment', 'Utilities', 'Healthcare', 'Education', 'Miscellaneous']
        
        X = df[feature_columns]
        
        # Target: Potential savings
        y_savings = df['Potential_Savings_Groceries'] + df['Potential_Savings_Transport'] + \
                   df['Potential_Savings_Eating_Out'] + df['Potential_Savings_Entertainment'] + \
                   df['Potential_Savings_Utilities'] + df['Potential_Savings_Healthcare'] + \
                   df['Potential_Savings_Education'] + df['Potential_Savings_Miscellaneous']
        
        # Train savings prediction model
        X_train, X_test, y_train, y_test = train_test_split(X, y_savings, test_size=0.2, random_state=42)
        
        self.savings_model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.savings_model.fit(X_train, y_train)
        
        # Train spending pattern model (overspending detection)
        total_expenses = df['Rent'] + df['Loan_Repayment'] + df['Insurance'] + df['Groceries'] + \
                       df['Transport'] + df['Eating_Out'] + df['Entertainment'] + df['Utilities'] + \
                       df['Healthcare'] + df['Education'] + df['Miscellaneous']
        
        # Create overspending binary target (expenses > 80% of income)
        overspending_threshold = df['Income'] * 0.8
        y_overspending = (total_expenses > overspending_threshold).astype(int)
        
        X_train_spend, X_test_spend, y_train_spend, y_test_spend = train_test_split(
            X, y_overspending, test_size=0.2, random_state=42)
        
        self.spending_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.spending_model.fit(X_train_spend, y_train_spend)
        
        self.is_trained = True
        
        return {
            'savings_score': self.savings_model.score(X_test, y_test),
            'spending_score': self.spending_model.score(X_test_spend, y_test_spend)
        }
    
    def predict_savings(self, user_data):
        """Predict potential savings for a user"""
        if not self.is_trained:
            return None
            
        # Encode categorical variables
        user_data_encoded = user_data.copy()
        for col, le in self.label_encoders.items():
            if col in user_data_encoded:
                user_data_encoded[col] = le.transform([user_data_encoded[col]])[0]
        
        # Prepare feature vector
        feature_columns = ['Income', 'Age', 'Dependents', 'Occupation', 'City_Tier',
                         'Rent', 'Loan_Repayment', 'Insurance', 'Groceries', 'Transport',
                         'Eating_Out', 'Entertainment', 'Utilities', 'Healthcare', 'Education', 'Miscellaneous']
        
        features = np.array([user_data_encoded[col] for col in feature_columns]).reshape(1, -1)
        
        predicted_savings = self.savings_model.predict(features)[0]
        return max(0, predicted_savings)  # Ensure non-negative
    
    def predict_overspending(self, user_data):
        """Predict if user is likely to overspend"""
        if not self.is_trained:
            return None
            
        # Encode categorical variables
        user_data_encoded = user_data.copy()
        for col, le in self.label_encoders.items():
            if col in user_data_encoded:
                user_data_encoded[col] = le.transform([user_data_encoded[col]])[0]
        
        # Prepare feature vector
        feature_columns = ['Income', 'Age', 'Dependents', 'Occupation', 'City_Tier',
                         'Rent', 'Loan_Repayment', 'Insurance', 'Groceries', 'Transport',
                         'Eating_Out', 'Entertainment', 'Utilities', 'Healthcare', 'Education', 'Miscellaneous']
        
        features = np.array([user_data_encoded[col] for col in feature_columns]).reshape(1, -1)
        
        overspending_prob = self.spending_model.predict_proba(features)[0][1]
        return overspending_prob

# Initialize ML model
ml_model = FinWellMLModel()

# Routes
@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid username or password')
    return render_template('login.html', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = RegisterForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful! Please log in.')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    # Get user's financial records
    financial_records = FinancialRecord.query.filter_by(user_id=current_user.id).all()
    
    # Calculate totals
    total_expenses = 0
    if financial_records:
        latest_record = financial_records[-1]
        total_expenses = (latest_record.rent or 0) + (latest_record.loan_repayment or 0) + \
                       (latest_record.insurance or 0) + (latest_record.groceries or 0) + \
                       (latest_record.transport or 0) + (latest_record.eating_out or 0) + \
                       (latest_record.entertainment or 0) + (latest_record.utilities or 0) + \
                       (latest_record.healthcare or 0) + (latest_record.education or 0) + \
                       (latest_record.miscellaneous or 0)
    
    # Get ML predictions
    predictions = {}
    if current_user.income and financial_records:
        user_data = {
            'Income': current_user.income,
            'Age': current_user.age or 30,
            'Dependents': current_user.dependents or 0,
            'Occupation': current_user.occupation or 'Professional',
            'City_Tier': current_user.city_tier or 'Tier_2',
            'Rent': latest_record.rent or 0,
            'Loan_Repayment': latest_record.loan_repayment or 0,
            'Insurance': latest_record.insurance or 0,
            'Groceries': latest_record.groceries or 0,
            'Transport': latest_record.transport or 0,
            'Eating_Out': latest_record.eating_out or 0,
            'Entertainment': latest_record.entertainment or 0,
            'Utilities': latest_record.utilities or 0,
            'Healthcare': latest_record.healthcare or 0,
            'Education': latest_record.education or 0,
            'Miscellaneous': latest_record.miscellaneous or 0
        }
        
        if ml_model.is_trained:
            predictions['potential_savings'] = ml_model.predict_savings(user_data)
            predictions['overspending_prob'] = ml_model.predict_overspending(user_data)
    
    return render_template('dashboard.html', 
                         financial_records=financial_records,
                         total_expenses=total_expenses,
                         predictions=predictions)

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    form = FinancialForm()
    
    if form.validate_on_submit():
        # Update user profile
        current_user.income = form.income.data
        current_user.age = form.age.data
        current_user.dependents = form.dependents.data
        current_user.occupation = form.occupation.data
        current_user.city_tier = form.city_tier.data
        
        # Create new financial record
        financial_record = FinancialRecord(
            user_id=current_user.id,
            rent=form.rent.data,
            loan_repayment=form.loan_repayment.data,
            insurance=form.insurance.data,
            groceries=form.groceries.data,
            transport=form.transport.data,
            eating_out=form.eating_out.data,
            entertainment=form.entertainment.data,
            utilities=form.utilities.data,
            healthcare=form.healthcare.data,
            education=form.education.data,
            miscellaneous=form.miscellaneous.data,
            desired_savings_percentage=form.desired_savings_percentage.data
        )
        
        db.session.add(financial_record)
        db.session.commit()
        
        flash('Financial profile updated successfully!')
        return redirect(url_for('dashboard'))
    
    # Pre-populate form with existing data
    if current_user.income:
        form.income.data = current_user.income
        form.age.data = current_user.age
        form.dependents.data = current_user.dependents
        form.occupation.data = current_user.occupation
        form.city_tier.data = current_user.city_tier
    
    return render_template('profile.html', form=form)

@app.route('/analytics')
@login_required
def analytics():
    financial_records = FinancialRecord.query.filter_by(user_id=current_user.id).all()
    
    if not financial_records:
        flash('Please add your financial information first.')
        return redirect(url_for('profile'))
    
    # Prepare data for visualizations
    latest_record = financial_records[-1]
    
    # Expense categories
    expense_categories = {
        'Rent': latest_record.rent or 0,
        'Groceries': latest_record.groceries or 0,
        'Transport': latest_record.transport or 0,
        'Entertainment': latest_record.entertainment or 0,
        'Utilities': latest_record.utilities or 0,
        'Healthcare': latest_record.healthcare or 0,
        'Education': latest_record.education or 0,
        'Miscellaneous': latest_record.miscellaneous or 0,
        'Insurance': latest_record.insurance or 0,
        'Loan Repayment': latest_record.loan_repayment or 0,
        'Eating Out': latest_record.eating_out or 0
    }
    
    # Create pie chart
    pie_data = go.Pie(
        labels=list(expense_categories.keys()),
        values=list(expense_categories.values()),
        hole=0.4
    )
    
    pie_fig = go.Figure(data=[pie_data])
    pie_fig.update_layout(
        title="Expense Distribution",
        height=400,
        margin=dict(t=50, b=50, l=50, r=50)
    )
    
    pie_json = json.dumps(pie_fig, cls=plotly.utils.PlotlyJSONEncoder)
    
    return render_template('analytics.html', pie_chart=pie_json)

@app.route('/recommendations')
@login_required
def recommendations():
    financial_records = FinancialRecord.query.filter_by(user_id=current_user.id).all()
    
    if not financial_records:
        flash('Please add your financial information first.')
        return redirect(url_for('profile'))
    
    latest_record = financial_records[-1]
    total_expenses = (latest_record.rent or 0) + (latest_record.loan_repayment or 0) + \
                   (latest_record.insurance or 0) + (latest_record.groceries or 0) + \
                   (latest_record.transport or 0) + (latest_record.eating_out or 0) + \
                   (latest_record.entertainment or 0) + (latest_record.utilities or 0) + \
                   (latest_record.healthcare or 0) + (latest_record.education or 0) + \
                   (latest_record.miscellaneous or 0)
    
    # Generate recommendations
    recommendations = []
    
    # Income vs Expenses analysis
    if current_user.income:
        expense_ratio = (total_expenses / current_user.income) * 100
        
        if expense_ratio > 80:
            recommendations.append({
                'type': 'warning',
                'title': 'High Expense Ratio',
                'message': f'Your expenses ({expense_ratio:.1f}% of income) are quite high. Consider reducing discretionary spending.'
            })
        elif expense_ratio < 50:
            recommendations.append({
                'type': 'success',
                'title': 'Good Expense Control',
                'message': f'Great job! Your expenses ({expense_ratio:.1f}% of income) are well within healthy limits.'
            })
    
    # Category-specific recommendations
    if latest_record.eating_out and latest_record.eating_out > (current_user.income or 0) * 0.1:
        recommendations.append({
            'type': 'info',
            'title': 'Reduce Eating Out',
            'message': f'Consider reducing eating out expenses (₹{latest_record.eating_out:.0f}) by cooking more at home.'
        })
    
    if latest_record.entertainment and latest_record.entertainment > (current_user.income or 0) * 0.05:
        recommendations.append({
            'type': 'info',
            'title': 'Entertainment Budget',
            'message': f'Your entertainment spending (₹{latest_record.entertainment:.0f}) could be optimized. Look for free or low-cost alternatives.'
        })
    
    # Savings recommendations
    if current_user.income and latest_record.desired_savings_percentage:
        current_savings = current_user.income - total_expenses
        desired_savings = current_user.income * (latest_record.desired_savings_percentage / 100)
        
        if current_savings < desired_savings:
            shortfall = desired_savings - current_savings
            recommendations.append({
                'type': 'warning',
                'title': 'Savings Goal',
                'message': f'You need to save ₹{shortfall:.0f} more to reach your {latest_record.desired_savings_percentage}% savings goal.'
            })
    
    return render_template('recommendations.html', recommendations=recommendations)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Train ML model if data file exists
        data_file = 'data.csv'
        if os.path.exists(data_file):
            print("Training ML models...")
            df = ml_model.load_data(data_file)
            scores = ml_model.train_models(df)
            print(f"Model training completed. Scores: {scores}")
        else:
            print("Data file not found. ML models will not be trained.")
    
    app.run(debug=True)
