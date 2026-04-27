"""Ex.1"

from sklearn.datasets import load_iris
import pandas as pd

iris = load_iris()

X = iris.data
Y = iris.target

print("=== Numarul de exemple si dimensiunea caracteristicilor ===")
print(f"Numar de exemple: {X.shape[0]}")
print(f"Numar de caracteristici: {X.shape[1]}")
print(f"Dimensiune totala (exemple x caracteristici): {X.shape}")

print("\n=== Denumirile coloanelor (atributelor) ===")
for i, name in enumerate(iris.feature_names):
    print(f"  Coloana {i+1}: {name}")

print("\n=== Numele claselor ===")
for i, name in enumerate(iris.target_names):
    print(f"  Clasa {i}: {name}")"""

"""Ex.2"

"from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

iris = load_iris()
X = iris.data
Y = iris.target

X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y,
    test_size=0.2,
    random_state=42
)

print("=== Forma subseturilor de date ===")
print(f"\nDate de antrenare (X_train): {X_train.shape}")
print(f"Etichete antrenare (y_train): {Y_train.shape}")
print(f"\nDate de testare  (X_test):  {X_test.shape}")
print(f"Etichete testare  (y_test):  {Y_test.shape}")

print(f"\n=== Verificare proporții ===")
print(f"Total exemple:        {X.shape[0]}")
print(f"Antrenare (80%):      {X_train.shape[0]} exemple")
print(f"Testare   (20%):      {X_test.shape[0]} exemple")"""

"""Ex.3"

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import numpy as np

iris = load_iris()
X = iris.data
Y = iris.target

X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("=== Primele 3 exemple ÎNAINTE de scalare (X_train) ===")
print(f"{'':>5} {'sepal length':>14} {'sepal width':>12} {'petal length':>13} {'petal width':>12}")
for i in range(3):
    vals = X_train[i]
    print(f"  [{i}]  {vals[0]:>12.2f}  {vals[1]:>10.4f}  {vals[2]:>11.4f}  {vals[3]:>10.4f}")

print("\n=== Primele 3 exemple DUPĂ scalare (X_train_scaled) ===")
print(f"{'':>5} {'sepal length':>14} {'sepal width':>12} {'petal length':>13} {'petal width':>12}")
for i in range(3):
    vals = X_train_scaled[i]
    print(f"  [{i}]  {vals[0]:>12.4f}   {vals[1]:>10.4f}   {vals[2]:>11.4f}   {vals[3]:>10.4f}")

print("\n=== Statistici înainte de scalare ===")
print(f"  Medie:    {np.mean(X_train, axis=0).round(4)}")
print(f"  Std dev:  {np.std(X_train, axis=0).round(4)}")

print("\n=== Statistici dupa scalare ===")
print(f"  Medie:    {np.mean(X_train_scaled, axis=0).round(4)}")
print(f"  Std dev:  {np.std(X_train_scaled, axis=0).round(4)}")"""

"""Ex.4"

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

iris = load_iris()
X = iris.data
Y = iris.target

X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y,
    test_size=0.2,
    random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=3)

knn.fit(X_train_scaled, Y_train)

Y_pred = knn.predict(X_test_scaled)

accuracy = accuracy_score(Y_test, Y_pred)

print("=== Model KNeighborsClassifier (k=3) ===")
print(f"\nParametri model:       k = {knn.n_neighbors}")
print(f"Exemple antrenare:     {X_train_scaled.shape[0]}")
print(f"Exemple testare:       {X_test_scaled.shape[0]}")

print(f"\n=== Rezultate ===")
print(f"Etichete reale:        {Y_test}")
print(f"Etichete prezise:      {Y_pred}")

correct   = sum(Y_test == Y_pred)
incorrect = sum(Y_test != Y_pred)
print(f"\nCorect clasificate:    {correct}/{len(Y_test)}")
print(f"Incorect clasificate:  {incorrect}/{len(Y_test)}")
print(f"\nAcuratețe pe testare:  {accuracy * 100:.2f}%")"""

"""Ex.5"

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

k_values    = range(1, 16)
accuracies  = []

print("=== Acuratețe pentru fiecare valoare k ===\n")
print(f"  {'k':>3}  |  {'Acuratețe':>10}  |  {'Corecte':>8}  |  {'Grafic'}")
print("  " + "-" * 55)

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)
    y_pred   = knn.predict(X_test_scaled)
    acc      = accuracy_score(y_test, y_pred)
    accuracies.append(acc)

    correct  = sum(y_test == y_pred)
    bar      = "█" * int(acc * 20)
    print(f"  k={k:>2}  |  {acc*100:>8.2f}%  |  {correct:>4}/{len(y_test)}      |  {bar}")

best_k   = k_values[accuracies.index(max(accuracies))]
best_acc = max(accuracies)
print(f"\n  Cel mai bun k = {best_k}  →  Acuratețe: {best_acc*100:.2f}%")

plt.figure(figsize=(10, 5))
plt.plot(k_values, [a * 100 for a in accuracies],
         marker='o', color='steelblue', linewidth=2, markersize=7, label='Acuratețe (%)')

plt.scatter([best_k], [best_acc * 100],
            color='red', zorder=5, s=120, label=f'Optim: k={best_k} ({best_acc*100:.1f}%)')

plt.title('Acuratețea KNN în funcție de valoarea k', fontsize=14, fontweight='bold')
plt.xlabel('Valoarea lui k (număr de vecini)', fontsize=12)
plt.ylabel('Acuratețe (%)', fontsize=12)
plt.xticks(k_values)
plt.yticks(range(90, 102, 2))
plt.ylim(90, 102)
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(fontsize=11)
plt.tight_layout()
plt.savefig('knn_acuratete_k.png', dpi=150)
plt.show()
print("\n  Graficul a fost salvat ca: knn_acuratete_k.png")"""

"""Ex.6"

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

iris = load_iris()
X = iris.data
y = iris.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train_scaled, y_train)
y_pred = knn.predict(X_test_scaled)

class_names = iris.target_names

cm = confusion_matrix(y_test, y_pred)

print("=== 6.1. Matricea de Confuzie ===\n")
print(f"{'':>15} {'Prezis: setosa':>15} {'Prezis: versicolor':>20} {'Prezis: virginica':>18}")
print("  " + "-" * 68)
for i, row_name in enumerate(class_names):
    print(f"  Real: {row_name:<12} {cm[i][0]:>13}   {cm[i][1]:>17}   {cm[i][2]:>16}")

print(f"\n  Matrice brută:\n{cm}")

fig, ax = plt.subplots(figsize=(7, 5))
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=class_names)
disp.plot(cmap='Blues', ax=ax, colorbar=False)
ax.set_title('Matricea de Confuzie — KNN (k=3)', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=150)
plt.show()

print("\n=== 6.2. Raport de Clasificare ===\n")
report = classification_report(y_test, y_pred, target_names=class_names)
print(report)

print("=== 6.3. Interpretare per clasă ===\n")
report_dict = classification_report(y_test, y_pred, target_names=class_names, output_dict=True)

for cls in class_names:
    metrics = report_dict[cls]
    print(f"     {cls.upper()}")
    print(f"     Precizie  : {metrics['precision']*100:.1f}%  → din toate prezisele '{cls}', câte sunt corecte")
    print(f"     Recall    : {metrics['recall']*100:.1f}%  → din toate realele '{cls}', câte au fost găsite")
    print(f"     F1-Score  : {metrics['f1-score']*100:.1f}%  → media armonică precizie/recall")
    print(f"     Suport    : {int(metrics['support'])} exemple reale\n")

best_class = max(class_names, key=lambda c: report_dict[c]['f1-score'])
print(f"  ✅ Clasa cel mai bine prezisă: '{best_class.upper()}'"
      f" (F1 = {report_dict[best_class]['f1-score']*100:.1f}%)")"""

"Ex.7"

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
import matplotlib.pyplot as plt
import numpy as np

iris = load_iris()
X = iris.data[:, 2:4]
y = iris.target
class_names = iris.target_names
colors = ['red', 'green', 'blue']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled  = scaler.transform(X_test)

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X_train_scaled, y_train)

print("=== 7.1. Grafic Scatter — Lungime vs Lățime Petală ===\n")

plt.figure(figsize=(9, 6))

for i, cls in enumerate(class_names):
    idx = y == i
    plt.scatter(
        X[idx, 0], X[idx, 1],
        c=colors[i], label=cls, edgecolors='black',
        s=80, alpha=0.8
    )

plt.title('Iris — Lungime vs Lățime Petală (2 caracteristici)', fontsize=13, fontweight='bold')
plt.xlabel('Lungime Petală (cm)', fontsize=12)
plt.ylabel('Lățime Petală (cm)', fontsize=12)
plt.legend(title='Clasă', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('scatter_petala.png', dpi=150)
plt.show()

print("  Graficul a fost salvat ca: scatter_petala.png\n")

print("=== 7.2. Predicție pentru o floare nouă ===\n")
print("  Introduceți valorile pentru o floare nouă:")

while True:
    try:
        lungime_petala = float(input("  Lungime petală (cm): "))
        latime_petala  = float(input("  Lățime petală  (cm): "))
        break
    except ValueError:
        print( "Introduceți un număr valid (ex: 4.5)\n")

floare_noua = np.array([[lungime_petala, latime_petala]])
floare_noua_scaled = scaler.transform(floare_noua)

predictie      = knn.predict(floare_noua_scaled)
probabilitati  = knn.predict_proba(floare_noua_scaled)[0]
clasa_prezisa  = class_names[predictie[0]]

print(f"\n  === Rezultat Predicție ===")
print(f"  Valori introduse   : lungime={lungime_petala} cm, lățime={latime_petala} cm")
print(f"  Clasă prezisă      : {clasa_prezisa.upper()}")
print(f"\n  Probabilități per clasă:")
for i, cls in enumerate(class_names):
    bar = "█" * int(probabilitati[i] * 20)
    print(f"    {cls:<12}: {probabilitati[i]*100:>6.1f}%  {bar}")

plt.figure(figsize=(9, 6))

for i, cls in enumerate(class_names):
    idx = y == i
    plt.scatter(
        X[idx, 0], X[idx, 1],
        c=colors[i], label=cls, edgecolors='black',
        s=80, alpha=0.8
    )

plt.scatter(
    lungime_petala, latime_petala,
    c='yellow', marker='*', s=300,
    edgecolors='black', linewidths=1.5,
    label=f'Floare nouă → {clasa_prezisa}', zorder=5
)

plt.title('Iris — Predicție floare nouă pe grafic scatter', fontsize=13, fontweight='bold')
plt.xlabel('Lungime Petală (cm)', fontsize=12)
plt.ylabel('Lățime Petală (cm)', fontsize=12)
plt.legend(title='Clasă', fontsize=11)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('scatter_predictie.png', dpi=150)
plt.show()

print(f"\n  Graficul cu predicția a fost salvat ca: scatter_predictie.png")