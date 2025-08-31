from flask import Flask, render_template, request, redirect, url_for, jsonify
import os
import cv2

app = Flask(__name__)

# Directory where captured images will be saved
UPLOAD_FOLDER = 'static/images'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Home / Dashboard
@app.route('/')
def dashboard():
    return render_template('screen1_dashboard.html')

# Screen 2: Camera
@app.route('/camera')
def camera():
    return render_template('screen2_camera.html')

# Screen 3: Game
@app.route('/game')
def game():
    return render_template('screen3_game.html')

# Screen 4: Gallery
@app.route('/gallery')
def gallery():
    image_files = os.listdir(app.config['UPLOAD_FOLDER'])
    print("📂 Files in static/images:", image_files)

    # Only include images with proper extensions
    images = [f'images/{img}' for img in image_files if img.lower().endswith(('.png', '.jpg', '.jpeg'))]
    print("🖼️ Images being sent to frontend:", images)

    return render_template('screen4_gallery.html', images=images)

# Image Upload and Area Calculation
@app.route('/upload_image', methods=['POST'])
def upload_image():
    file = request.files['image']
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    # Load and compute area
    img = cv2.imread(filepath)
    h, w = img.shape[:2]
    area = h * w

    return jsonify({'filename': file.filename, 'area': area})

# Run the app
if __name__ == '__main__':
    print("✅ Flask app is starting...")
    app.run(debug=True)
