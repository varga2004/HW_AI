"""Ex.1 & Ex.2"

from sklearn.datasets import load_wine

wine = load_wine(as_frame=True)
df = wine.frame

print(df.head())"""

"""Ex.3"

from sklearn.datasets import load_wine

wine = load_wine()

for i, feature in enumerate(wine.feature_names, start=1):
    print(f"{i}. {feature}")"""

"""Ex.4"

from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

wine = load_wine()

X = wine.data[:, [0, 6]]
y = wine.target
feature_names = ['alcohol', 'flavanoids']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(max_depth=2, random_state=42)
model.fit(X_train, y_train)

plt.figure(figsize=(14, 6))
plot_tree(
    model,
    feature_names=feature_names,
    class_names=wine.target_names,
    filled=True,
    rounded=True,
    fontsize=12
)
plt.title('Arbore de Decizie — Alcohol si Flavanoids (max_depth=2)', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('arbore_decizie.png', dpi=150)
plt.show()

print("=== Structura arborelui ===")
print(f"  Adancime maxima     : {model.get_depth()}")
print(f"  Numar de noduri     : {model.tree_.node_count}")
print(f"  Numar de frunze     : {model.tree_.n_leaves}")

print("=== Nodul radacina (Nivelul 1) ===")
print(f"  Conditie           : alcohol <= {model.tree_.threshold[0]:.2f}")
print(f"  Exemple in nod     : {int(model.tree_.n_node_samples[0])}")

print("=== Nodurile de pe Nivelul 2 ===")
print(f"  Stanga  (alcohol <= {model.tree_.threshold[0]:.2f})")
print(f"    Conditie         : flavanoids <= {model.tree_.threshold[1]:.2f}")
print(f"    Exemple in nod   : {int(model.tree_.n_node_samples[1])}")

print(f"  Dreapta (alcohol >  {model.tree_.threshold[0]:.2f})")
print(f"    Conditie         : flavanoids <= {model.tree_.threshold[2]:.2f}")
print(f"    Exemple in nod   : {int(model.tree_.n_node_samples[2])}")

accuracy = model.score(X_test, y_test)
print(f"=== Acuratete pe setul de testare ===")
print(f"  Acuratete          : {accuracy * 100:.2f}%")"""

"""Ex.5"

from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split

wine = load_wine()

X = wine.data
y = wine.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(max_depth=None, random_state=42)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)

print(f"Adancime arbore : {model.get_depth()}")
print(f"Numar de noduri : {model.tree_.node_count}")
print(f"Numar de frunze : {model.tree_.n_leaves}")
print(f"Acuratete       : {accuracy * 100:.2f}%")"""

"Ex.6"

from sklearn.datasets import load_wine
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

wine = load_wine()

X = wine.data
y = wine.target

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

importances = model.feature_importances_
feature_names = wine.feature_names

sorted_idx = importances.argsort()[::-1]

print("Importanta caracteristicilor")
for i, idx in enumerate(sorted_idx, start=1):
    bar = "█" * int(importances[idx] * 40)
    print(f"  {i:>2}. {feature_names[idx]:<35} {importances[idx]:.4f}  {bar}")

print(f"\n  Acuratete pe testare : {model.score(X_test, y_test) * 100:.2f}%")

plt.figure(figsize=(10, 6))
plt.barh(
    [feature_names[i] for i in sorted_idx[::-1]],
    importances[sorted_idx[::-1]],
    color='steelblue', edgecolor='black'
)
plt.title('Importanta Caracteristicilor — Arbore de Decizie (Wine)', fontsize=13, fontweight='bold')
plt.xlabel('Importanta', fontsize=12)
plt.ylabel('Caracteristica', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5, axis='x')
plt.tight_layout()
plt.savefig('arbore_decizie.png', dpi=150)
plt.show()

print ("\n Graficul a fost salvat ca: arbore_decizie.png")