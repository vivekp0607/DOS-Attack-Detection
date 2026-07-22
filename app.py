from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# =========================
# Load Model & Objects
# =========================
model = pickle.load(open('model/dos_model.pkl', 'rb'))
le_protocol = pickle.load(open('model/le_protocol.pkl', 'rb'))
le_service = pickle.load(open('model/le_service.pkl', 'rb'))
le_flag = pickle.load(open('model/le_flag.pkl', 'rb'))
scaler = pickle.load(open('model/scaler.pkl', 'rb'))

# =========================
# Home Route
# =========================
@app.route('/')
def home():
    return render_template('index.html')


# =========================
# Prediction Route
# =========================
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # -------------------------
        # Get User-Friendly Inputs
        # -------------------------
        duration = float(request.form['duration'])

        protocol = request.form['protocol_type']
        service = request.form['service']
        flag = request.form['connection_status']

        src_bytes = float(request.form['client_data_sent'])
        dst_bytes = float(request.form['server_data_received'])

        # -------------------------
        # Encode Text Inputs
        # -------------------------
        protocol = le_protocol.transform([protocol])[0]
        service = le_service.transform([service])[0]
        flag = le_flag.transform([flag])[0]

        # -------------------------
        # Prepare Features
        # -------------------------
        features = np.array([[
            duration,
            protocol,
            service,
            flag,
            src_bytes,
            dst_bytes
        ]])

        # Scale
        features = scaler.transform(features)

        # -------------------------
        # Predict
        # -------------------------
        prediction = model.predict(features)

        if prediction[0] == 1:
            result = "🚨 DoS Attack Detected"
        else:
            result = "✅ Normal Traffic"

        return render_template('index.html', prediction_text=result)

    except Exception as e:
        return render_template('index.html', prediction_text=f"Error: {str(e)}")


# =========================
# Run App
# =========================
if __name__ == "__main__":
    app.run(debug=True)