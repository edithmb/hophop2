import pandas as pd
import numpy as np
import io
import base64
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import matplotlib
matplotlib.use('Agg')

# Definimos estilos una vez
colores_pastel = ["#FF9AA2", "#FFB7B2", "#FFDAC1", "#E2F0CB", "#B5EAD7"]
color_texto = "#5D4037"

plt.rcParams.update({
    "figure.figsize": (10, 6),
    "font.family": "sans-serif",
    "text.color": color_texto,
    "axes.labelcolor": color_texto,
    "xtick.color": color_texto,
    "ytick.color": color_texto,
    "axes.edgecolor": color_texto,
    "axes.linewidth": 1.5,
    "grid.color": "#FFDAC1",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
    "figure.facecolor": "none",
    "axes.facecolor": "none",
    "axes.spines.top": False,
    "axes.spines.right": False
})
sns.set_palette(sns.color_palette(colores_pastel))

def generar_grafica_puntuaciones(json_data):
    """Recibe JSON string, devuelve imagen Base64 del histograma"""
    df = pd.read_json(io.StringIO(json_data))

    plt.figure()
    sns.histplot(df['puntos_totales'], bins=15, kde=True, color='#FFB347', edgecolor=color_texto, linewidth=1)
    plt.title('Distribució de Puntuacions', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Punts', fontsize=12)
    plt.ylabel('Freqüència', fontsize=12)
    plt.tight_layout()

    # Convertir a Base64
    buf = io.BytesIO()
    plt.savefig(buf, format='png', transparent=True, dpi=100)
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return img_str

def generar_grafica_animales(json_data):
    """Recibe JSON string, devuelve imagen Base64 del boxplot"""
    df = pd.read_json(io.StringIO(json_data))
    df['animal'] = df['animal'].str.capitalize() # Corregir nombres

    plt.figure()
    sns.boxplot(data=df, x='animal', y='puntos_totales', hue='animal', legend=False,
                palette=colores_pastel,
                boxprops=dict(edgecolor=color_texto, linewidth=1.5),
                whiskerprops=dict(color=color_texto, linewidth=1.5),
                capprops=dict(color=color_texto, linewidth=1.5),
                medianprops=dict(color=color_texto, linewidth=1.5))
    plt.title('Rendiment per Animal', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Animal', fontsize=12)
    plt.ylabel('Punts', fontsize=12)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', transparent=True, dpi=100)
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return img_str

def generar_grafica_importancia(json_data):
    """Entrena modelo y devuelve imagen Base64 de importancia"""
    df = pd.read_json(io.StringIO(json_data))

    # Preprocesamiento rápido para el modelo
    # Calculamos el target 'returning_player' igual que en Colab
    media_puntos = df['puntos_totales'].mean()
    def definir_retorno(row):
        score = 0
        if row['puntos_totales'] > media_puntos: score += 1
        if row['tiempo_juego_segundos'] > 40: score += 1
        if row['obstaculos_evitados'] > 10: score += 1
        return 1 if score >= 2 else 0

    df['returning_player'] = df.apply(definir_retorno, axis=1)

    features = ['tiempo_juego_segundos','puntos_totales','frutas_comidas', 'dulces_comidos', 'vidas_perdidas']
    X = df[features]
    y = df['returning_player']

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X, y)

    # Gráfica
    plt.figure()
    importances = pd.Series(model.feature_importances_, index=features).sort_values()
    importances.plot(kind='barh', color='#FF9AA2', edgecolor=color_texto, linewidth=1)
    plt.title('Factors de Retenció (IA)', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Importància', fontsize=12)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', transparent=True, dpi=100)
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode('utf-8')
    plt.close()
    return img_str

def obtener_precision_modelo(json_data):
    """Devuelve solo el número de precisión"""
    df = pd.read_json(io.StringIO(json_data))

    media_puntos = df['puntos_totales'].mean()
    def definir_retorno(row):
        score = 0
        if row['puntos_totales'] > media_puntos: score += 1
        if row['tiempo_juego_segundos'] > 40: score += 1
        if row['obstaculos_evitados'] > 10: score += 1
        return 1 if score >= 2 else 0
    df['returning_player'] = df.apply(definir_retorno, axis=1)

    features = ['tiempo_juego_segundos','puntos_totales','frutas_comidas', 'dulces_comidos', 'vidas_perdidas']
    X = df[features]
    y = df['returning_player']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=50, random_state=42)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    return f"{accuracy*100:.1f}%"