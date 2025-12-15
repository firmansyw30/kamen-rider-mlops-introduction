import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_LOCAL_PATH = os.path.join(BASE_DIR, "..", "models", "kamen_rider_model.h5")

MODEL_BUCKET = "kamen-rider-mlops-introduction"
MODEL_BLOB_PATH = "models/kamen_rider_efficientnet.h5"

CONFIDENCE_THRESHOLD = 0.6


CLASS_NAMES = ['Kamen_Rider', 'Kamen_Rider_Agito', 'Kamen_Rider_Amazon', 
               'Kamen_Rider_Blade', 'Kamen_Rider_Build', 'Kamen_Rider_Decade', 
               'Kamen_Rider_Drive', 'Kamen_Rider_Fourze', 'Kamen_Rider_Gaim', 
               'Kamen_Rider_Geats', 'Kamen_Rider_Ghost', 'Kamen_Rider_Kabuto', 
               'Kamen_Rider_Kiva', 'Kamen_Rider_Revice', 'Kamen_Rider_Ryuki', 
               'Kamen_Rider_Saber', 'Kamen_Rider_Stronger', 'Kamen_Rider_Super-1', 
               'Kamen_Rider_V3', 'Kamen_Rider_W', 'Kamen_Rider_Wizard', 
               'Kamen_Rider_X', 'Kamen_Rider_Zero-One', 'Kamen_Rider_Zi-O', 
               'Shin_Kamen_Rider_Prologue'
            ]

