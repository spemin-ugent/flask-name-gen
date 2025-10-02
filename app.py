from flask import Flask, render_template, request
from name_generator.generator import generate_names
from name_generator.words import BUSINESS_TYPES

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', business_types=BUSINESS_TYPES)

@app.route('/generate', methods=['POST'])
def generate():
    business_type = request.form.get('business_type')
    names = generate_names(business_type)
    return render_template('results.html', names=names, business_type=business_type)

if __name__ == '__main__':
    app.run(debug=True)