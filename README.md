# FinWell - Personal Finance Pattern Prediction Model

![FinWell Logo](https://img.shields.io/badge/FinWell-Personal%20Finance-blue?style=for-the-badge&logo=chart-line)

## 🌟 Overview

FinWell is an AI-powered personal finance management application that analyzes spending patterns, predicts overspending behavior, and provides intelligent recommendations for better budget management and savings optimization. Built with Flask and modern web technologies, it offers a comprehensive solution for personal financial health.

## 🎯 Key Features

### 🤖 AI-Powered Predictions
- **Spending Pattern Analysis**: Machine learning models analyze your financial behavior
- **Overspending Detection**: Predict potential budget issues before they occur
- **Savings Optimization**: Get personalized recommendations for better savings

### 📊 Smart Analytics
- **Interactive Visualizations**: Beautiful charts and graphs using Plotly
- **Expense Distribution**: Visual breakdown of spending categories
- **Financial Health Score**: Comprehensive assessment of your financial wellness

### 🔐 Secure User Management
- **User Authentication**: Secure signup and login system
- **Personal Profiles**: Customizable financial profiles
- **Data Privacy**: Your financial data is secure and private

### 💡 Personalized Recommendations
- **Smart Suggestions**: AI-generated recommendations based on your profile
- **Savings Goals**: Track and achieve your financial objectives
- **Budget Optimization**: Tips for reducing expenses and increasing savings

## 🚀 Technology Stack

### Backend
- **Flask**: Web framework for Python
- **SQLAlchemy**: Database ORM
- **Flask-Login**: User session management
- **Werkzeug**: Security utilities

### Machine Learning
- **Scikit-learn**: ML algorithms (Random Forest)
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computing

### Frontend
- **Bootstrap 5**: Responsive UI framework
- **Font Awesome**: Icons and graphics
- **Plotly**: Interactive charts and visualizations
- **Custom CSS**: Modern, appealing design

### Database
- **SQLite**: Lightweight database for development

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## 🛠️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Firewell
```

### 2. Create Virtual Environment
```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## 📊 Dataset

The application uses a comprehensive personal finance dataset (`data.csv`) containing:
- Income and demographic information
- Detailed expense categories (rent, groceries, transport, etc.)
- Savings goals and potential savings calculations
- Financial behavior patterns

## 🎨 Features Overview

### 1. Landing Page
- Modern, responsive design
- Feature highlights and benefits
- Clear call-to-action buttons

### 2. User Authentication
- Secure registration and login
- Password hashing for security
- Session management

### 3. Dashboard
- Financial overview with key metrics
- AI-powered predictions and insights
- Quick access to all features

### 4. Financial Profile
- Comprehensive form for financial data
- Income, expenses, and savings goals
- Real-time calculations and tips

### 5. Analytics
- Interactive pie charts for expense distribution
- Visual insights into spending patterns
- Financial health indicators

### 6. Recommendations
- Personalized AI-generated suggestions
- Savings optimization tips
- Financial health scoring

## 🤖 Machine Learning Models

### Savings Prediction Model
- **Algorithm**: Random Forest Regressor
- **Features**: Income, age, dependents, occupation, city tier, all expense categories
- **Target**: Potential savings across all categories
- **Purpose**: Predict how much a user can potentially save

### Overspending Detection Model
- **Algorithm**: Random Forest Classifier
- **Features**: Same as savings model
- **Target**: Binary classification (overspending vs. normal spending)
- **Purpose**: Predict risk of overspending based on spending patterns

## 📱 User Interface

### Design Principles
- **Modern & Clean**: Minimalist design with focus on usability
- **Responsive**: Works seamlessly on desktop, tablet, and mobile
- **Accessible**: Clear typography and intuitive navigation
- **Interactive**: Engaging charts and visualizations

### Color Scheme
- **Primary**: Gradient blue-purple (#667eea to #764ba2)
- **Success**: Green (#28a745)
- **Warning**: Yellow (#ffc107)
- **Danger**: Red (#dc3545)
- **Info**: Blue (#17a2b8)

## 🔒 Security Features

- Password hashing using Werkzeug
- Session-based authentication
- CSRF protection with Flask-WTF
- Secure form validation
- SQL injection prevention with SQLAlchemy ORM

## 📈 Performance Features

- Efficient database queries
- Optimized ML model training
- Responsive design for all devices
- Fast loading times with CDN resources

## 🚀 Deployment

### Local Development
```bash
python app.py
```

### Production Deployment
1. Set up a production WSGI server (e.g., Gunicorn)
2. Configure a production database (PostgreSQL recommended)
3. Set up environment variables for security
4. Deploy to cloud platform (Heroku, AWS, etc.)

## 📝 Usage Guide

### Getting Started
1. **Register**: Create a new account with username, email, and password
2. **Login**: Sign in to access your dashboard
3. **Profile Setup**: Complete your financial profile with income and expenses
4. **Explore**: Use the dashboard, analytics, and recommendations features

### Adding Financial Data
1. Navigate to the Profile page
2. Fill in your monthly income and personal details
3. Add your expense categories
4. Set your desired savings percentage
5. Save your profile

### Understanding Analytics
- **Expense Distribution**: See how your money is allocated across categories
- **Financial Health Score**: Get an overall assessment of your financial wellness
- **Trends**: Track changes in your spending patterns over time

### Following Recommendations
- Review AI-generated suggestions
- Implement actionable advice
- Track progress toward savings goals
- Adjust your financial strategy as needed

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Dataset provided for personal finance analysis
- Bootstrap for responsive UI components
- Font Awesome for icons
- Plotly for interactive visualizations
- Flask community for excellent documentation

## 📞 Support

For support, email support@finwell.com or create an issue in the repository.

---

**FinWell** - Empowering your financial journey with AI-powered insights! 🚀💰
