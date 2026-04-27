# ============================================================
# ml_engine.py — MOTEUR ML (LOGIQUE SÉPARÉE DE L'INTERFACE)
# ============================================================

import pandas as pd
import numpy as np
import pickle
import os


class MLEngine:
    def __init__(self, models_dir=None, csv_path=None):
        # Chemin relatif au fichier ml_engine.py
        base = os.path.dirname(os.path.abspath(__file__))
        self.models_dir = models_dir or os.path.join(base, "models")
        # csv_path pointe vers le dossier parent (projet/)
        self.csv_path = csv_path or os.path.join(base, "..", "Housing.csv")

        self.models = {}
        self.current_model = None
        self.current_model_name = None
        self.model_data = {}

        self.df = None
        self.df_encoded = None
        self.prediction_history = []

    # -------------------------------------------------------
    # CHARGER TOUS LES MODÈLES
    # -------------------------------------------------------
    def load_model(self):
        """Alias de load_models() pour compatibilité avec app.py."""
        return self.load_models()

    def load_models(self):
        if not os.path.exists(self.models_dir):
            raise FileNotFoundError(f"Dossier models introuvable : {self.models_dir}")

        for file in sorted(os.listdir(self.models_dir)):
            if file.endswith(".pkl"):
                path = os.path.join(self.models_dir, file)
                with open(path, 'rb') as f:
                    data = pickle.load(f)
                    name = file.replace(".pkl", "")
                    self.models[name] = data

        if not self.models:
            raise RuntimeError("Aucun modèle trouvé.")

        # Modèle par défaut : RandomForest si disponible
        default = "RandomForest" if "RandomForest" in self.models else list(self.models.keys())[0]
        self.set_model(default)

    def get_available_models(self):
        return list(self.models.keys())

    def set_model(self, model_name):
        if model_name not in self.models:
            raise ValueError(f"Modèle introuvable : {model_name}")
        self.current_model_name = model_name
        self.model_data = self.models[model_name]
        self.current_model = self.model_data['model']

    # -------------------------------------------------------
    # DATA
    # -------------------------------------------------------
    def load_data(self, csv_path=None):
        path = csv_path or self.csv_path

        self.df = pd.read_csv(path)
        self.df_encoded = self.df.copy()

        binary_cols = ['mainroad', 'guestroom', 'basement',
                       'hotwaterheating', 'airconditioning', 'prefarea']

        for col in binary_cols:
            if col in self.df_encoded.columns:
                self.df_encoded[col] = self.df_encoded[col].map({'yes': 1, 'no': 0})

        furnishing_map = {'unfurnished': 0, 'semi-furnished': 1, 'furnished': 2}
        if 'furnishingstatus' in self.df_encoded.columns:
            self.df_encoded['furnishingstatus'] = \
                self.df_encoded['furnishingstatus'].map(furnishing_map)

        return self.df

    def load_custom_csv(self, filepath):
        """Charge un CSV personnalisé et rafraîchit les données."""
        df = pd.read_csv(filepath)
        self.df = df
        self.df_encoded = df.copy()

        binary_cols = ['mainroad', 'guestroom', 'basement',
                       'hotwaterheating', 'airconditioning', 'prefarea']
        for col in binary_cols:
            if col in self.df_encoded.columns:
                self.df_encoded[col] = self.df_encoded[col].map({'yes': 1, 'no': 0})

        furnishing_map = {'unfurnished': 0, 'semi-furnished': 1, 'furnished': 2}
        if 'furnishingstatus' in self.df_encoded.columns:
            self.df_encoded['furnishingstatus'] = \
                self.df_encoded['furnishingstatus'].map(furnishing_map)
        return df

    # -------------------------------------------------------
    # ACCESSEURS POUR GRAPHIQUES
    # -------------------------------------------------------
    def get_price_data(self):
        """Retourne le DataFrame original (avec colonnes texte)."""
        if self.df is None:
            raise RuntimeError("Données non chargées. Appelez load_data() d'abord.")
        return self.df.copy()

    def get_correlation_matrix(self):
        """Retourne la matrice de corrélation sur données encodées numériques."""
        if self.df_encoded is None:
            raise RuntimeError("Données non chargées.")
        numeric = self.df_encoded.select_dtypes(include=[np.number])
        return numeric.corr()

    # -------------------------------------------------------
    # PRÉDICTION
    # -------------------------------------------------------
    def predict(self, area, bedrooms, bathrooms, stories,
                mainroad, guestroom, basement, hotwaterheating,
                airconditioning, parking, prefarea, furnishingstatus):
        if self.current_model is None:
            raise RuntimeError("Aucun modèle sélectionné")

        binary_map = {'yes': 1, 'no': 0, 1: 1, 0: 0}
        furn_map = {'unfurnished': 0, 'semi-furnished': 1, 'furnished': 2,
                    0: 0, 1: 1, 2: 2}

        input_data = pd.DataFrame([{
            'area':             float(area),
            'bedrooms':         int(bedrooms),
            'bathrooms':        int(bathrooms),
            'stories':          int(stories),
            'mainroad':         binary_map.get(mainroad, 0),
            'guestroom':        binary_map.get(guestroom, 0),
            'basement':         binary_map.get(basement, 0),
            'hotwaterheating':  binary_map.get(hotwaterheating, 0),
            'airconditioning':  binary_map.get(airconditioning, 0),
            'parking':          int(parking),
            'prefarea':         binary_map.get(prefarea, 0),
            'furnishingstatus': furn_map.get(furnishingstatus, 1),
        }])

        feature_names = self.model_data.get('feature_names', list(input_data.columns))
        input_data = input_data[feature_names]

        prediction = self.current_model.predict(input_data)[0]

        record = input_data.iloc[0].to_dict()
        record['model'] = self.current_model_name
        record['predicted_price'] = float(prediction)
        self.prediction_history.append(record)

        return float(prediction)

    # -------------------------------------------------------
    # INFOS
    # -------------------------------------------------------
    def get_model_info(self):
        if not self.model_data:
            return {}
        return {
            'name': self.current_model_name,
            'r2_score': self.model_data.get('r2_score', 0),
            'mae': self.model_data.get('mae', 0),
            'feature_importances': self.model_data.get('feature_importances', {}),
            'data_stats': self.model_data.get('data_stats', {}),
        }

    def get_prediction_history(self):
        return self.prediction_history

    def save_predictions_to_csv(self, filepath):
        if not self.prediction_history:
            return
        pd.DataFrame(self.prediction_history).to_csv(filepath, index=False)

    def predict_with_model(self, model_name, area, bedrooms, bathrooms, stories,
                           mainroad, guestroom, basement, hotwaterheating,
                           airconditioning, parking, prefarea, furnishingstatus):
        """Prédit avec un modèle spécifique sans changer le modèle courant."""
        if model_name not in self.models:
            raise ValueError(f"Modèle non trouvé : {model_name}")

        saved_name = self.current_model_name
        saved_data = self.model_data
        saved_model = self.current_model

        try:
            self.set_model(model_name)
            result = self.predict(area, bedrooms, bathrooms, stories,
                                  mainroad, guestroom, basement, hotwaterheating,
                                  airconditioning, parking, prefarea, furnishingstatus)
        finally:
            self.current_model_name = saved_name
            self.model_data = saved_data
            self.current_model = saved_model

        return result
