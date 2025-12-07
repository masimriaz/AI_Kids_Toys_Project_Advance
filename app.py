from flask import Flask, render_template, request, jsonify, session, redirect
from datetime import datetime
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Initialize AI client (OpenAI or Groq)
if os.getenv('GROQ_API_KEY'):
    # Use Groq (FREE alternative)
    client = OpenAI(
        api_key=os.getenv('GROQ_API_KEY'),
        base_url="https://api.groq.com/openai/v1"
    )
    AI_MODEL = "llama-3.1-8b-instant"
    AI_PROVIDER = "Groq (FREE)"
else:
    # Use OpenAI
    client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    AI_MODEL = "gpt-3.5-turbo"
    AI_PROVIDER = "OpenAI"

TOYS = [
    {
        'id': 1,
        'name': 'Super Robot Builder',
        'price': 49.99,
        'category': 'Robots',
        'description': 'Build your own programmable robot! Learn coding while having fun.',
        'image': 'https://images.unsplash.com/photo-1563207153-f403bf289096?w=400',
        'age': '8+',
        'stock': 15
    },
    {
        'id': 2,
        'name': 'AI Learning Tablet',
        'price': 79.99,
        'category': 'Educational',
        'description': 'Interactive tablet with AI-powered learning games.',
        'image': 'https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?w=400',
        'age': '6+',
        'stock': 20
    },
    {
        'id': 3,
        'name': 'Space Explorer Set',
        'price': 34.99,
        'category': 'Science',
        'description': 'Explore the universe with this amazing space kit!',
        'image': 'https://images.unsplash.com/photo-1614732414444-096e5f1122d5?w=400',
        'age': '7+',
        'stock': 25
    },
    {
        'id': 4,
        'name': 'Magic Art Studio',
        'price': 29.99,
        'category': 'Creative',
        'description': 'Create amazing digital art with AI assistance!',
        'image': 'https://images.unsplash.com/photo-1513364776144-60967b0f800f?w=400',
        'age': '5+',
        'stock': 30
    },
    {
        'id': 5,
        'name': 'Coding Adventure Game',
        'price': 39.99,
        'category': 'Educational',
        'description': 'Learn programming through exciting adventures!',
        'image': 'https://images.unsplash.com/photo-1550745165-9bc0b252726f?w=400',
        'age': '9+',
        'stock': 18
    },
    {
        'id': 6,
        'name': 'Smart Drone Kit',
        'price': 89.99,
        'category': 'Technology',
        'description': 'Build and fly your own programmable drone!',
        'image': 'https://images.unsplash.com/photo-1473968512647-3e447244af8f?w=400',
        'age': '10+',
        'stock': 10
    }
]

def get_chatbot_response(user_message):
    """Get response with OpenAI or intelligent fallback"""
    try:
        products_info = "\n".join([f"- {toy['name']}: ${toy['price']}, {toy['description']}, Age: {toy['age']}, Category: {toy['category']}" for toy in TOYS])
        
        system_prompt = f"""You are ToyBot, a helpful AI assistant. You can:
        
        1. Help customers shop for educational toys at AI Kids Toys store
        2. Answer general knowledge questions
        
        Available Products:
        {products_info}
        
        Instructions:
        - Answer ALL questions directly and accurately
        - For toy shopping: recommend products, discuss prices/ages/features
        - For general questions: provide factual, brief answers
        - Use emojis occasionally
        - Keep responses 2-3 sentences
        - Be friendly and helpful
        """
        
        response = client.chat.completions.create(
            model=AI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            max_tokens=200,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    except Exception as e:
        return get_smart_fallback_response(user_message)

def get_smart_fallback_response(user_message):
    """Intelligent fallback when OpenAI is unavailable"""
    msg = user_message.lower()
    
    # Greetings
    if any(word in msg for word in ['hi', 'hello', 'hey']):
        return "👋 Hi! I'm ToyBot! I can help you find the perfect toy. What age group are you shopping for?"
    
    # Age-based recommendations
    if 'age' in msg or 'year' in msg or 'old' in msg:
        ages = [int(s) for s in msg.split() if s.isdigit()]
        if ages:
            age = ages[0]
            toys = [t for t in TOYS if int(t['age'].replace('+', '')) <= age]
            if toys:
                toy = toys[0]
                return f"🎉 For {age} year olds, I recommend {toy['name']}! It's ${toy['price']} and perfect for learning. Check it out in our shop!"
        return "🎯 We have toys for ages 5-12+! Tell me the age and I'll find the perfect match!"
    
    # Price/budget queries
    if any(word in msg for word in ['price', 'cost', 'budget', 'cheap', 'expensive']):
        prices = [int(s) for s in msg.split() if s.isdigit()]
        if prices:
            budget = prices[0]
            toys = [t for t in TOYS if t['price'] <= budget]
            if toys:
                toy = toys[0]
                return f"💰 Under ${budget}? Try {toy['name']} at ${toy['price']}! {toy['description']}"
        return f"💵 Our toys range from ${min(t['price'] for t in TOYS)} to ${max(t['price'] for t in TOYS)}. What's your budget?"
    
    # Category searches
    if 'robot' in msg:
        toy = next(t for t in TOYS if 'Robot' in t['name'])
        return f"🤖 Check out {toy['name']}! ${toy['price']}, {toy['description']}"
    
    if any(word in msg for word in ['education', 'learn', 'school']):
        toys = [t for t in TOYS if t['category'] == 'Educational']
        return f"📚 Educational toys: {', '.join(t['name'] for t in toys)}. All help kids learn while having fun!"
    
    if 'drone' in msg or 'fly' in msg:
        toy = next(t for t in TOYS if 'Drone' in t['name'])
        return f"✈️ {toy['name']} is amazing! ${toy['price']}, {toy['description']}"
    
    if 'art' in msg or 'creative' in msg or 'draw' in msg:
        toy = next(t for t in TOYS if 'Art' in t['name'])
        return f"🎨 {toy['name']} is perfect! ${toy['price']}, {toy['description']}"
    
    # Recommendations
    if any(word in msg for word in ['recommend', 'suggest', 'best', 'popular']):
        return "⭐ Our most popular toys are the Super Robot Builder (🤖 $49.99) and AI Learning Tablet (📱 $79.99)! Both are amazing for learning!"
    
    # Thanks
    if 'thank' in msg:
        return "🎉 You're welcome! Happy shopping! Need anything else?"
    
    # Default
    return "🤖 I'm ToyBot! Ask me about toy prices, ages, or categories. I can help you find the perfect toy! What are you looking for?"

@app.route('/')
def home():
    if 'cart' not in session:
        session['cart'] = []
    return render_template('index.html', toys=TOYS, cart_count=len(session['cart']))

@app.route('/shop')
def shop():
    if 'cart' not in session:
        session['cart'] = []
    category = request.args.get('category', 'all')
    
    if category == 'all':
        filtered_toys = TOYS
    else:
        filtered_toys = [toy for toy in TOYS if toy['category'].lower() == category.lower()]
    
    return render_template('shop.html', toys=filtered_toys, category=category, cart_count=len(session['cart']))

@app.route('/product/<int:product_id>')
def product(product_id):
    if 'cart' not in session:
        session['cart'] = []
    toy = next((toy for toy in TOYS if toy['id'] == product_id), None)
    if toy:
        return render_template('product.html', toy=toy, cart_count=len(session['cart']))
    return "Product not found", 404

@app.route('/cart')
def cart():
    if 'cart' not in session:
        session['cart'] = []
    
    cart_items = []
    total = 0
    for item in session['cart']:
        toy = next((t for t in TOYS if t['id'] == item['id']), None)
        if toy:
            cart_items.append({**toy, 'quantity': item['quantity']})
            total += toy['price'] * item['quantity']
    
    return render_template('cart.html', cart_items=cart_items, total=total, cart_count=len(session['cart']))

@app.route('/api/cart/add', methods=['POST'])
def add_to_cart():
    if 'cart' not in session:
        session['cart'] = []
    
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    existing_item = next((item for item in session['cart'] if item['id'] == product_id), None)
    
    if existing_item:
        existing_item['quantity'] += quantity
    else:
        session['cart'].append({'id': product_id, 'quantity': quantity})
    
    session.modified = True
    return jsonify({'success': True, 'cart_count': len(session['cart'])})

@app.route('/api/cart/remove', methods=['POST'])
def remove_from_cart():
    if 'cart' not in session:
        session['cart'] = []
    
    data = request.get_json()
    product_id = data.get('product_id')
    
    session['cart'] = [item for item in session['cart'] if item['id'] != product_id]
    session.modified = True
    
    return jsonify({'success': True, 'cart_count': len(session['cart'])})

@app.route('/api/cart/update', methods=['POST'])
def update_cart():
    if 'cart' not in session:
        session['cart'] = []
    
    data = request.get_json()
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)
    
    for item in session['cart']:
        if item['id'] == product_id:
            item['quantity'] = quantity
            break
    
    session.modified = True
    return jsonify({'success': True})

@app.route('/checkout')
def checkout():
    if 'cart' not in session or len(session['cart']) == 0:
        return redirect('/cart')
    
    cart_items = []
    total = 0
    for item in session['cart']:
        toy = next((t for t in TOYS if t['id'] == item['id']), None)
        if toy:
            cart_items.append({**toy, 'quantity': item['quantity']})
            total += toy['price'] * item['quantity']
    
    return render_template('checkout.html', cart_items=cart_items, total=total, cart_count=len(session['cart']))

@app.route('/api/checkout', methods=['POST'])
def process_checkout():
    if 'cart' not in session or len(session['cart']) == 0:
        return jsonify({'success': False, 'message': 'Cart is empty'}), 400
    
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    address = data.get('address')
    
    if not all([name, email, address]):
        return jsonify({'success': False, 'message': 'All fields are required'}), 400
    
    # Clear cart after successful checkout
    session['cart'] = []
    session.modified = True
    
    return jsonify({'success': True, 'message': 'Order placed successfully!'})

@app.route('/thank-you')
def thank_you():
    if 'cart' not in session:
        session['cart'] = []
    return render_template('thank_you.html', cart_count=len(session['cart']))

@app.route('/about')
def about():
    if 'cart' not in session:
        session['cart'] = []
    return render_template('about.html', cart_count=len(session['cart']))

@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({'error': 'No message provided'}), 400
    
    bot_response = get_chatbot_response(user_message)
    
    return jsonify({
        'response': bot_response,
        'timestamp': datetime.now().strftime('%H:%M')
    })

if __name__ == '__main__':
    print("🚀 Starting AI Kids Toys Advanced Website...")
    print("📱 Open: http://localhost:5000")
    print(f"🤖 AI Chatbot: {AI_PROVIDER}")
    app.run(debug=True, port=5000)
