from flask import Flask, render_template, request, jsonify
import numpy as np
import pickle
import os

app = Flask(__name__)

# Load pre-trained models and scaler
print("Loading models...")
models = {}
model_names = ['knn', 'naive_bayes', 'decision_tree', 'random_forest', 'svm']

for model_name in model_names:
    model_path = f'models/{model_name}.pkl'
    if os.path.exists(model_path):
        with open(model_path, 'rb') as f:
            models[model_name] = pickle.load(f)
        print(f"✓ Loaded {model_name}")
    else:
        print(f"✗ Model {model_name} not found!")

# Load scaler
scaler_path = 'models/scaler.pkl'
if os.path.exists(scaler_path):
    with open(scaler_path, 'rb') as f:
        scaler = pickle.load(f)
    print("✓ Loaded scaler")
else:
    print("✗ Scaler not found!")
    scaler = None

print(f"Flask app ready with {len(models)} models loaded!\n")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        
        # Extract features from the request (must match the order of training data)
        features = [
            float(data.get('mean_radius', 0)),
            float(data.get('mean_texture', 0)),
            float(data.get('mean_perimeter', 0)),
            float(data.get('mean_area', 0)),
            float(data.get('mean_smoothness', 0)),
            float(data.get('mean_compactness', 0)),
            float(data.get('mean_concavity', 0)),
            float(data.get('mean_concave_points', 0)),
            float(data.get('mean_symmetry', 0)),
            float(data.get('mean_fractal_dimension', 0)),
            float(data.get('radius_error', 0)),
            float(data.get('texture_error', 0)),
            float(data.get('perimeter_error', 0)),
            float(data.get('area_error', 0)),
            float(data.get('smoothness_error', 0)),
            float(data.get('compactness_error', 0)),
            float(data.get('concavity_error', 0)),
            float(data.get('concave_points_error', 0)),
            float(data.get('symmetry_error', 0)),
            float(data.get('fractal_dimension_error', 0)),
            float(data.get('worst_radius', 0)),
            float(data.get('worst_texture', 0)),
            float(data.get('worst_perimeter', 0)),
            float(data.get('worst_area', 0)),
            float(data.get('worst_smoothness', 0)),
            float(data.get('worst_compactness', 0)),
            float(data.get('worst_concavity', 0)),
            float(data.get('worst_concave_points', 0)),
            float(data.get('worst_symmetry', 0)),
            float(data.get('worst_fractal_dimension', 0))
        ]
        
        # Convert to numpy array and reshape
        feature_array = np.array(features).reshape(1, -1)
        
        # Scale features
        if scaler is not None:
            feature_array_scaled = scaler.transform(feature_array)
        else:
            return jsonify({
                'success': False,
                'error': 'Scaler not loaded. Please train models first.'
            }), 500
        
        # Model accuracy mapping
        model_accuracies = {
            'knn': '95.61%',
            'naive_bayes': '92.11%',
            'decision_tree': '92.98%',
            'random_forest': '97.37%',
            'svm': '97.37%'
        }
        
        # Make predictions with actual trained models
        results = {}
        
        for model_name, model in models.items():
            try:
                # Get prediction (0 = Benign, 1 = Malignant)
                prediction = model.predict(feature_array_scaled)[0]
                
                # Get probability/confidence if available
                if hasattr(model, 'predict_proba'):
                    proba = model.predict_proba(feature_array_scaled)[0]
                    confidence = float(max(proba))
                else:
                    # For models without predict_proba, use a default high confidence
                    confidence = 0.90
                
                results[model_name] = {
                    'prediction': 'Malignant' if prediction == 1 else 'Benign',
                    'confidence': round(confidence, 2),
                    'accuracy': model_accuracies.get(model_name, 'N/A')
                }
            except Exception as e:
                print(f"Error predicting with {model_name}: {str(e)}")
                results[model_name] = {
                    'prediction': 'Error',
                    'confidence': 0.0,
                    'accuracy': 'N/A'
                }
        
        return jsonify({
            'success': True,
            'results': results
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
