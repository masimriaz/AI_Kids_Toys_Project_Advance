# 🤖 AI Kids Toys - Advanced E-Commerce Platform

Professional e-commerce website with AI-powered chatbot, shopping cart, and modern UI built with Flask and Bootstrap.

## ✨ Features

### 🛒 E-Commerce Functionality
- **Shopping Cart** - Add, remove, update quantities
- **Checkout System** - Complete order processing
- **Product Catalog** - 6 AI-powered educational toys
- **Category Filtering** - Browse by category
- **Product Details** - Comprehensive product pages with reviews

### 🤖 AI Chatbot (Groq/OpenAI)
- **Smart Recommendations** - AI suggests products based on age, budget, interests
- **General Knowledge** - Answers any questions (not just products)
- **Product Information** - Detailed info about toys
- **Natural Conversations** - Powered by Groq (FREE) or OpenAI

### 🎨 Modern UI/UX
- **Professional Design** - Bootstrap 5 with custom styling
- **Hero Banners** - Eye-catching landing sections
- **Product Cards** - Hover effects and animations
- **Customer Reviews** - Star ratings and testimonials
- **Responsive** - Works on all devices

### 📄 Pages
1. **Home** - Hero banner, featured products, testimonials
2. **Shop** - Product grid with filters
3. **Product Details** - Specs, reviews, add to cart
4. **Cart** - Manage items, update quantities
5. **Checkout** - Order form with validation
6. **Thank You** - Order confirmation with confetti
7. **About** - Company story, team, values

## 🚀 Quick Start

### 1. Install Dependencies
```bash
cd AI_Kids_Toys_Project_Advance
pip install -r requirements.txt
```

### 2. Get FREE AI API Key (Groq)
- Visit: https://console.groq.com
- Sign up (FREE, no credit card)
- Get API key from: https://console.groq.com/keys

### 3. Configure Environment
```bash
# Copy example file
copy .env.example .env

# Edit .env and add your Groq API key
GROQ_API_KEY=gsk-your-key-here
```

### 4. Run the App
```bash
python app.py
```

Open: http://localhost:5000

## 📦 Project Structure

```
AI_Kids_Toys_Project_Advance/
├── app.py                      # Flask application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── static/
│   ├── css/
│   │   └── style.css         # Custom styles
│   └── js/
│       └── script.js         # Cart & chatbot logic
└── templates/
    ├── index.html            # Home page
    ├── shop.html             # Shop page
    ├── product.html          # Product details
    ├── cart.html             # Shopping cart
    ├── checkout.html         # Checkout form
    ├── thank_you.html        # Order confirmation
    └── about.html            # About page
```

## 🤖 AI Chatbot Setup

### Option 1: Groq (FREE - Recommended)
1. Get key: https://console.groq.com/keys
2. Add to `.env`: `GROQ_API_KEY=gsk-your-key-here`
3. Run app - chatbot works!

### Option 2: OpenAI (Paid)
1. Get key: https://platform.openai.com/api-keys
2. Add to `.env`: `OPENAI_API_KEY=sk-your-key-here`
3. Add credits to account
4. Run app

See `FREE_AI_SETUP.md` for detailed instructions.

## 🎯 Key Technologies

- **Backend**: Flask (Python)
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **AI**: Groq API (FREE) or OpenAI API
- **Session Management**: Flask sessions for cart
- **Styling**: Custom CSS with gradients and animations

## 🌟 Features Breakdown

### Shopping Cart
- Add/remove items
- Update quantities
- Real-time total calculation
- Session-based storage

### AI Chatbot
- Product recommendations
- Price queries
- Age-based suggestions
- General knowledge Q&A
- Natural language processing

### Checkout Process
1. View cart
2. Fill shipping info
3. Place order
4. Confirmation page with confetti

### UI/UX
- Gradient backgrounds
- Hover animations
- Product image zoom
- Star ratings
- Customer reviews
- Trust badges
- Responsive design

## 📚 Learning Objectives

This project teaches:
- Flask web development
- Session management
- API integration (AI)
- Bootstrap framework
- JavaScript DOM manipulation
- E-commerce workflows
- Modern UI/UX design

## 🎓 Built For

AI Superheroes Workshop - Teaching kids about AI, web development, and e-commerce!

## 📝 License

MIT License - Free for educational use

## 🎉 Have Fun!

Explore, learn, and build amazing things! 🚀

---

**Note**: This is an educational project. For production use, add:
- Database (SQLite/PostgreSQL)
- User authentication
- Payment gateway integration
- Order management system
- Email notifications
- Security enhancements
