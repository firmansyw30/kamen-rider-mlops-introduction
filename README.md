# 🧠 Image Classification API
The Image Classification API is a FastAPI application designed to classify kamen rider images using a machine learning model. The project provides a simple and efficient way to integrate image classification capabilities into various applications. The core features of the project include loading a machine learning model, defining API endpoints for image prediction, and preprocessing images for prediction.

## 🚀 Features
- **Model Loading**: The application loads a machine learning model when it starts, ensuring the model is available for use. I'm using Google Collab for training model
- **Image Preprocessing**: The application preprocesses input images by converting them to RGB, resizing them, and applying EfficientNet preprocessing.
- **Prediction**: The application uses the loaded model to predict the class of the preprocessed image, returning the top predictions based on confidence levels.
- **Health Check**: The application provides a health check endpoint to verify the model's status.
- **CORS Support**: The application has CORS middleware enabled, allowing for cross-origin requests.

## 🛠️ Tech Stack
- **FastAPI**: A modern, fast (high-performance), web framework for building APIs.
- **PIL (Python Imaging Library)**: Used for image processing.
- **TensorFlow**: A machine learning library used for loading and running the model.
- **Google Cloud Storage**: Used for interacting with Google Cloud Storage to download the model if it's not locally available.
- **NumPy**: Used for numerical computations.
- **OS**: Used for working with file paths and directories.

## 📦 Installation
### Prerequisites
- Python 3.8 or higher
- pip
- Google Cloud SDK (for downloading the model from GCS)

### Installation
1. Clone the repository: `git clone https://github.com/your-repo/image-classification-api.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Set up Google Cloud SDK (if using GCS)
4. Make sure the model exist

### Running Locally
1. Run the application: `uvicorn main:app --host 0.0.0.0 --port 8000`
2. Access the API: `http://localhost:8000/docs`

## 💻 Usage
- Send a POST request to the `/predict` endpoint with an image file to get the prediction results.
- Use the `/health` endpoint to check the application's status and whether the model is loaded.

## 📂 Project Structure
```markdown
.
├── app
│   ├── __init__.py
│   ├── config.py
│   ├── inference.py
│   ├── model_loader.py
│   └── main.py
├── requirements.txt
└── README.md
```

## 📸 Screenshots

## 🤝 Contributing
Contributions are welcome! Please submit a pull request with your changes and a brief description of what you've added or fixed.

## 📝 License
This project is licensed under the MIT License. See LICENSE for details.

## 📬 Contact
For questions or feedback, please contact us at [firmansyahwicaksono30@gmail.com](mailto:firmansyahwicaksono30@gmail.com).

## 💖 Thanks Message
Thanks for visit
