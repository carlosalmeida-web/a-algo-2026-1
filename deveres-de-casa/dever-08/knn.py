from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

dados = load_breast_cancer()

X = dados.data
y = dados.target

X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, random_state=42
)

normalizador = StandardScaler()

X_treino = normalizador.fit_transform(X_treino)
X_teste = normalizador.transform(X_teste)

valores_k = [1, 3, 5]
metricas = {
    "Euclidiana": "euclidean",
    "Manhattan": "manhattan"
}

melhor_acuracia = 0
melhor_k = None
melhor_metrica = None

print("=== RESULTADOS DO KNN ===\n")

for nome_metrica, metrica in metricas.items():
    for k in valores_k:
        modelo = KNeighborsClassifier(n_neighbors=k, metric=metrica)
        modelo.fit(X_treino, y_treino)

        previsoes = modelo.predict(X_teste)
        acuracia = accuracy_score(y_teste, previsoes)

        print(f"K = {k} | Distância: {nome_metrica} | Acurácia: {acuracia:.4f}")

        if acuracia > melhor_acuracia:
            melhor_acuracia = acuracia
            melhor_k = k
            melhor_metrica = nome_metrica

print("\n=== RESPOSTAS ===")
print(f"1. Qual K teve melhor desempenho? K = {melhor_k}")
print(f"2. Qual métrica obteve melhor resultado? Distância {melhor_metrica}")
print("3. O que aconteceu com K muito pequeno? Com K muito pequeno, o modelo fica mais sensível aos dados de treino e pode sofrer overfitting.")
print("4. Por que normalizar é importante? Porque o KNN calcula distâncias, e dados em escalas diferentes podem prejudicar o resultado.")