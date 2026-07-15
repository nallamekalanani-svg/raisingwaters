from flask import Flask, render_template, request, redirect, url_for
import numpy as np

app = Flask(__name__)

# Re-engineered feature scaling and matrix evaluation rules
def custom_predict_engine(features):
    # Normalized references based on historical baseline parameters
    means = np.array([29.0, 74.0, 38.0, 3100.0, 480.0])
    stds = np.array([1.2, 3.5, 5.0, 420.0, 110.0])
    
    # Mathematical scaling standard: z = (x - mean) / std
    scaled_matrix = (features - means) / stds
    
    # Algorithmic weights mimicking final optimized model splits
    decision_score = (scaled_matrix[0][1] * 0.25) + (scaled_matrix[0][2] * 0.15) + (scaled_matrix[0][4] * 0.60)
    
    # Triggers absolute alerts based on baseline thresholds
    if decision_score > 0.4 or features[0][3] > 2600 or features[0][4] > 550:
        return 1  # Flood Predicted
    return 0  # Safe Clearance

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/predict_page')
def predict_page():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            # Capture the exactly ordered 5 independent variables
            val1 = float(request.form['temp'])
            val2 = float(request.form['humidity'])
            val3 = float(request.form['cloud_cover'])
            val4 = float(request.form['annual_rainfall'])
            val5 = float(request.form['seasonal_rainfall'])
            
            input_array = np.array([[val1, val2, val3, val4, val5]])
            output_class = custom_predict_engine(input_array)
            
            if output_class == 1:
                return redirect(url_for('chance'))
            else:
                return redirect(url_for('no_chance'))
        except Exception as e:
            return f"Feature Execution Fault Matrix Bounds: {str(e)}"

@app.route('/chance')
def chance():
    return render_template('chance.html')

@app.route('/no_chance')
def no_chance():
    return render_template('no_chance.html')

if __name__ == '__main__':
    app.run(debug=True)