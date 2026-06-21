from flask import Flask, render_template, request, jsonify
import time
import random

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/scrape', methods=['POST'])
def start_scraping():
    data = request.json
    keyword = data.get('keyword', '')
    location = data.get('location', '')
    platform = data.get('platform', 'Google')
    
    time.sleep(2) 
    
    domains = ["gmail.com", "outlook.com", "yahoo.com", "business.com"]
    mock_leads = []
    
    for i in range(1, 8):
        name = f"{keyword.capitalize()} Specialist {i}"
        company = f"{keyword.replace(' ', '')}{location.capitalize()} Ltd"
        email = f"info@{company.lower().replace(' ', '')}.com" if i % 2 == 0 else f"{keyword.lower()}{i}@{random.choice(domains)}"
        phone = f"+1 (555) {random.randint(100, 999)}-{random.randint(1000, 9999)}"
        
        mock_leads.append({
            "id": i,
            "name": name,
            "company": company,
            "email": email,
            "phone": phone,
            "source": platform
        })
        
    return jsonify({"success": True, "data": mock_leads})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
