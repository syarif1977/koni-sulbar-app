#!/usr/bin/env python
"""
Script untuk test model Random Forest
"""

import pandas as pd
from model import RandomForestModel
import matplotlib.pyplot as plt

def main():
    # Load data
    df = pd.read_csv('data_atlet.csv')
    print(f"✅ Data Loaded: {len(df)} atlet")
    print(f"Kolom: {list(df.columns)}")
    
    # Initialize model
    model = RandomForestModel(task_type='classification', model_name='rf_model_test.pkl')
    print("\n🤖 Model initialized...")
    
    # Prepare data
    df_model = df.copy()
    
    # Convert date to numeric
    df_model["Umur"] = (pd.Timestamp.now() - pd.to_datetime(df_model["Tanggal Lahir"])).dt.days // 365
    df_model = df_model.drop(["Tanggal Lahir", "Nama Atlet", "Pelatih", "Tahun Bergabung"], axis=1)
    
    categorical_cols = ["Jenis Kelamin", "Cabang Olahraga", "Kabupaten"]
    
    print(f"\n📊 Training with {len(df_model)} samples...")
    
    # Train model
    metrics = model.train(
        df_model,
        target_column="Kategori Performa",
        categorical_columns=categorical_cols,
        test_size=0.2
    )
    
    print(f"\n✅ Model Training Complete!")
    print(f"   Akurasi: {metrics['accuracy']:.2%}")
    print(f"   Training Data: {metrics['train_size']} samples")
    print(f"   Testing Data: {metrics['test_size']} samples")
    
    # Feature importance
    print(f"\n📊 Top Feature Importance:")
    importance_df = model.get_feature_importance(top_n=6)
    print(importance_df.to_string(index=False))
    
    # Test prediction
    print(f"\n🔮 Testing Prediction...")
    test_data = {
        "Jenis Kelamin": "Laki-laki",
        "Cabang Olahraga": "Sepak Bola",
        "Kabupaten": "Manado",
        "Umur": 22,
        "Tinggi Badan (cm)": 170,
        "Berat Badan (kg)": 65
    }
    
    prediction = model.predict(test_data)
    proba = model.predict_proba(test_data)
    
    print(f"   Input: {test_data}")
    print(f"   Prediction: {prediction}")
    print(f"   Probabilities: Rendah={proba[0]:.1%}, Sedang={proba[1]:.1%}, Tinggi={proba[2]:.1%}")
    
    # Save model
    print(f"\n💾 Saving model...")
    model.save_model()
    print(f"   Model saved to: rf_model_test.pkl")
    
    # Visualize
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Feature importance
    importance_df.plot(x='feature', y='importance', kind='barh', ax=ax1, legend=False)
    ax1.set_xlabel('Importance Score')
    ax1.set_title('Feature Importance')
    
    # Prediction probabilities
    categories = ['Rendah', 'Sedang', 'Tinggi']
    ax2.bar(categories, proba, color=['#ff6b6b', '#ffd93d', '#51cf66'])
    ax2.set_ylabel('Probability')
    ax2.set_title('Prediction Probabilities')
    ax2.set_ylim([0, 1])
    
    plt.tight_layout()
    plt.savefig('model_test_results.png', dpi=100, bbox_inches='tight')
    print(f"   Chart saved to: model_test_results.png")
    
    print(f"\n✅ All tests completed successfully!")

if __name__ == "__main__":
    main()
