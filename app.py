from flask import Flask, render_template, request, session, jsonify

app = Flask(__name__)
app.secret_key = 'change-this-secret'

# in-memory votes
votes = {}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/restaurants', methods=['POST'])
def show_restaurants():
    address = request.form['address']
    members = [m.strip() for m in request.form['members'].split(',')]
    session['address'] = address
    session['members'] = members
    return render_template('restaurants.html', address=address, api_key='YOUR_GOOGLE_MAPS_KEY')

@app.route('/vote', methods=['POST'])
def vote():
    data = request.get_json()
    name = data['name']
    votes[name] = votes.get(name, 0) + 1
    return jsonify({'votes': votes[name]})

if __name__ == '__main__':
    app.run(debug=True)
