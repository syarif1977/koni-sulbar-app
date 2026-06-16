import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, mean_squared_error, r2_score
import pickle
import os

class RandomForestModel:
    """
    Model Random Forest untuk prediksi performa atlet
    """
    
    def __init__(self, task_type='classification', model_name='rf_model.pkl'):
        """
        Initialize Random Forest Model
        
        Parameters:
        - task_type: 'classification' atau 'regression'
        - model_name: nama file untuk menyimpan model
        """
        self.task_type = task_type
        self.model_name = model_name
        self.model = None
        self.label_encoders = {}
        self.feature_names = None
        self.is_trained = False
        
        if task_type == 'classification':
            self.model = RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            )
        else:
            self.model = RandomForestRegressor(
                n_estimators=100,
                max_depth=10,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                n_jobs=-1
            )
    
    def preprocess_data(self, df, target_column, categorical_columns=None):
        """
        Preprocessing data sebelum training
        
        Parameters:
        - df: DataFrame
        - target_column: nama kolom target
        - categorical_columns: list kolom kategori
        """
        df = df.copy()
        
        if categorical_columns is None:
            categorical_columns = []
        
        # Encode categorical features
        X = df.drop(target_column, axis=1)
        y = df[target_column]
        
        for col in categorical_columns:
            if col in X.columns:
                le = LabelEncoder()
                X[col] = le.fit_transform(X[col].astype(str))
                self.label_encoders[col] = le
        
        # Convert non-numeric columns
        for col in X.columns:
            if X[col].dtype == 'object':
                le = LabelEncoder()
                X[col] = le.fit_transform(X[col].astype(str))
                self.label_encoders[col] = le
        
        self.feature_names = X.columns.tolist()
        
        return X, y
    
    def train(self, df, target_column, categorical_columns=None, test_size=0.2):
        """
        Train Random Forest Model
        
        Parameters:
        - df: DataFrame
        - target_column: nama kolom target
        - categorical_columns: list kolom kategori
        - test_size: proporsi test set
        
        Returns:
        - metrics: dictionary berisi metrik evaluasi
        """
        X, y = self.preprocess_data(df, target_column, categorical_columns)
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=42
        )
        
        self.model.fit(X_train, y_train)
        self.is_trained = True
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        
        if self.task_type == 'classification':
            accuracy = accuracy_score(y_test, y_pred)
            metrics = {
                'accuracy': accuracy,
                'train_size': len(X_train),
                'test_size': len(X_test),
                'classification_report': classification_report(y_test, y_pred)
            }
        else:
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            r2 = r2_score(y_test, y_pred)
            metrics = {
                'mse': mse,
                'rmse': rmse,
                'r2': r2,
                'train_size': len(X_train),
                'test_size': len(X_test)
            }
        
        return metrics
    
    def predict(self, data):
        """
        Prediksi menggunakan trained model
        
        Parameters:
        - data: dict atau DataFrame dengan fitur input
        
        Returns:
        - prediction
        """
        if not self.is_trained:
            raise ValueError("Model belum ditraining. Lakukan training terlebih dahulu.")
        
        if isinstance(data, dict):
            data = pd.DataFrame([data])
        
        # Preprocess input
        for col in data.columns:
            if col in self.label_encoders:
                data[col] = self.label_encoders[col].transform(data[col].astype(str))
            elif data[col].dtype == 'object':
                le = self.label_encoders.get(col)
                if le:
                    data[col] = le.transform(data[col].astype(str))
        
        return self.model.predict(data)[0]
    
    def predict_proba(self, data):
        """
        Prediksi probabilitas (hanya untuk classification)
        
        Parameters:
        - data: dict atau DataFrame
        
        Returns:
        - probability array
        """
        if self.task_type != 'classification':
            raise ValueError("predict_proba hanya tersedia untuk classification tasks")
        
        if isinstance(data, dict):
            data = pd.DataFrame([data])
        
        # Preprocess input
        for col in data.columns:
            if col in self.label_encoders:
                data[col] = self.label_encoders[col].transform(data[col].astype(str))
        
        return self.model.predict_proba(data)[0]
    
    def get_feature_importance(self, top_n=10):
        """
        Dapatkan feature importance
        
        Returns:
        - DataFrame dengan feature importance
        """
        if not self.is_trained:
            raise ValueError("Model belum ditraining.")
        
        importance_df = pd.DataFrame({
            'feature': self.feature_names,
            'importance': self.model.feature_importances_
        }).sort_values('importance', ascending=False).head(top_n)
        
        return importance_df
    
    def save_model(self):
        """Save model ke file"""
        with open(self.model_name, 'wb') as f:
            pickle.dump({
                'model': self.model,
                'label_encoders': self.label_encoders,
                'feature_names': self.feature_names,
                'task_type': self.task_type,
                'is_trained': self.is_trained
            }, f)
    
    def load_model(self):
        """Load model dari file"""
        if os.path.exists(self.model_name):
            with open(self.model_name, 'rb') as f:
                data = pickle.load(f)
                self.model = data['model']
                self.label_encoders = data['label_encoders']
                self.feature_names = data['feature_names']
                self.task_type = data['task_type']
                self.is_trained = data['is_trained']
            return True
        return False
