function toggleChatbot() {
    const chatbot = document.getElementById('chatbot');
    chatbot.classList.toggle('active');
}

function openChatbot() {
    const chatbot = document.getElementById('chatbot');
    chatbot.classList.add('active');
}

function closeChatbot() {
    const chatbot = document.getElementById('chatbot');
    chatbot.classList.remove('active');
}

async function sendMessage() {
    const input = document.getElementById('userInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    addMessage(message, 'user');
    input.value = '';
    
    const typingDiv = document.createElement('div');
    typingDiv.className = 'bot-message typing';
    typingDiv.innerHTML = '<strong>ToyBot:</strong> <span class="spinner-border spinner-border-sm"></span> Typing...';
    document.getElementById('chatMessages').appendChild(typingDiv);
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: message })
        });
        
        const data = await response.json();
        typingDiv.remove();
        addMessage(data.response, 'bot');
        
    } catch (error) {
        typingDiv.remove();
        addMessage('Oops! Something went wrong. Please try again! 😅', 'bot');
    }
}

function addMessage(message, sender) {
    const messagesDiv = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = sender === 'user' ? 'user-message' : 'bot-message';
    
    if (sender === 'user') {
        messageDiv.innerHTML = `<strong>You:</strong> ${message}`;
    } else {
        messageDiv.innerHTML = `<strong>ToyBot:</strong> ${message}`;
    }
    
    messagesDiv.appendChild(messageDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
}

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

async function addToCart(productId) {
    const quantity = document.getElementById('quantity') ? parseInt(document.getElementById('quantity').value) : 1;
    
    try {
        const response = await fetch('/api/cart/add', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ product_id: productId, quantity: quantity })
        });
        
        const data = await response.json();
        
        if (data.success) {
            updateCartCount(data.cart_count);
            showToast('🎉 Added to cart successfully!');
        }
    } catch (error) {
        showToast('❌ Failed to add to cart. Please try again.');
    }
}

async function removeFromCart(productId) {
    try {
        const response = await fetch('/api/cart/remove', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ product_id: productId })
        });
        
        const data = await response.json();
        
        if (data.success) {
            location.reload();
        }
    } catch (error) {
        showToast('❌ Failed to remove item. Please try again.');
    }
}

async function updateQuantity(productId, quantity) {
    if (quantity < 1) return;
    
    try {
        const response = await fetch('/api/cart/update', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ product_id: productId, quantity: parseInt(quantity) })
        });
        
        const data = await response.json();
        
        if (data.success) {
            location.reload();
        }
    } catch (error) {
        showToast('❌ Failed to update quantity. Please try again.');
    }
}

function updateCartCount(count) {
    const cartBadge = document.getElementById('cartCount');
    if (cartBadge) {
        cartBadge.textContent = count;
    }
}

function showToast(message) {
    const toast = document.createElement('div');
    toast.className = 'position-fixed top-0 end-0 p-3';
    toast.style.zIndex = '9999';
    toast.innerHTML = `
        <div class="toast show" role="alert">
            <div class="toast-body bg-success text-white rounded">
                ${message}
            </div>
        </div>
    `;
    document.body.appendChild(toast);
    
    setTimeout(() => {
        toast.remove();
    }, 3000);
}

document.addEventListener('DOMContentLoaded', function() {
    console.log('🚀 AI Kids Toys Advanced Website Loaded!');
    console.log('🛒 Shopping Cart Ready!');
});
