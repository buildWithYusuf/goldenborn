from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

properties = [
    {
        'id': 1,
        'title': '3BHK Villa near Eldico City IIM road',
        'location': 'Bithauli',
        'price': '₹85 Lakh',
        'image': 'house1.jpg',
        'description': 'Spacious 3BHK house with garden and swiming Area.'
    },
    {
        'id': 2,
        'title': '2BHK Budget Flat in Gomti nagar',
        'location': 'Gomti Nagar extension',
        'price': '₹50 Lakh',
        'image': 'house2.jpg',
        'description': 'Affordable and well-located flat ideal for families.'
    },
    {
        'id': 3,
        'title': 'Luxury Villa in Alambagh Area',
        'location': '',
        'price': '₹2.1 crore',
        'image': 'house3.jpg',
        'description': 'Independent luxury villa with lawn and private pool'
    }
]

# Create customer database if not exists
def init_db():
    conn = sqlite3.connect('customers.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS customers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    mobile TEXT NOT NULL,
                    message TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def index():
    return render_template("index.html", properties=properties)

@app.route('/property/<int:id>')
def property_detail(id):
    property = next((p for p in properties if p["id"] == id), None)
    return render_template("property_detail.html", property=property)

@app.route('/contact')
def contact():
    return render_template("contact.html")

@app.route('/submit_contact', methods=['POST'])
def submit():
    name = request.form['name']
    mobile = request.form['mobile']
    message = request.form.get('message', '')

    if not name or not mobile:
        return "Name and Mobile are required!", 400

    conn = sqlite3.connect('customers.db')
    c = conn.cursor()
    c.execute("INSERT INTO customers (name, mobile, message) VALUES (?, ?, ?)", (name, mobile, message))
    conn.commit()
    conn.close()
    return redirect('/thankyou')

@app.route('/thankyou')
def thankyou():
    return render_template("thankyou.html")

if __name__ == '__main__':
    app.run(debug=True, port=8080)

