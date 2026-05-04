"""Ex.1"

from sklearn.datasets import load_diabetes
import pandas as pd

diabetes = load_diabetes()

df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

print(df.head())"""

"""Ex.2"

from sklearn.datasets import load_diabetes
import pandas as pd

diabetes = load_diabetes()

df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

print("=== Primele 5 randuri ===")
print(df.head(5))"""

"""Ex.3"

from sklearn.datasets import load_diabetes

diabetes = load_diabetes()

print(diabetes.feature_names)"""

"""Ex.4"

from sklearn.datasets import load_diabetes
import pandas as pd

diabetes = load_diabetes()

df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

print("=== Toate Statisticile ===")
print(df.describe())

print("=== Statistici individuale pentru coloana 'bmi' ===")
print(f"  Media            : {df['bmi'].mean():.6f}")
print(f"  Deviatia standard: {df['bmi'].std():.6f}")
print(f"  Valoarea minima  : {df['bmi'].min():.6f}")
print(f"  Valoarea maxima  : {df['bmi'].max():.6f}")
print(f"  Mediana          : {df['bmi'].median():.6f}")"""

"""Ex.5"

from sklearn.datasets import load_diabetes
import pandas as pd
import matplotlib.pyplot as plt

diabetes = load_diabetes()
df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)

plt.figure(figsize=(8, 5))
plt.hist(df['bmi'], bins=20, color='steelblue', edgecolor='black')

plt.title('Histograma caracteristicii BMI', fontsize=14, fontweight='bold')
plt.xlabel('Valoare BMI (normalizata)', fontsize=12)
plt.ylabel('Frecventa', fontsize=12)

plt.axvline(df['bmi'].mean(),   color='red',    linestyle='--', linewidth=1.5, label=f"Media: {df['bmi'].mean():.4f}")
plt.axvline(df['bmi'].median(), color='orange', linestyle='--', linewidth=1.5, label=f"Mediana: {df['bmi'].median():.4f}")

plt.legend(fontsize=11)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('histograma_bmi.png', dpi=150)
plt.show()

print("=== Statistici BMI ===")
print(f"  Media            : {df['bmi'].mean():.6f}")
print(f"  Deviatia standard: {df['bmi'].std():.6f}")
print(f"  Valoarea minima  : {df['bmi'].min():.6f}")
print(f"  Valoarea maxima  : {df['bmi'].max():.6f}")
print(f"  Mediana          : {df['bmi'].median():.6f}")
print("\n  Graficul a fost salvat ca: histograma_bmi.png")"""

"""Ex.6"

from sklearn.datasets import load_diabetes
import pandas as pd
import matplotlib.pyplot as plt

diabetes = load_diabetes()
df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

scatter1 = axes[0].scatter(
    df['bmi'], df['target'],
    c=df['target'], cmap='coolwarm',
    alpha=0.7, edgecolors='black', linewidths=0.4, s=60
)
axes[0].set_title('BMI vs Variabila Tinta', fontsize=13, fontweight='bold')
axes[0].set_xlabel('BMI (normalizat)', fontsize=12)
axes[0].set_ylabel('Progresia diabetului (target)', fontsize=12)
axes[0].grid(True, linestyle='--', alpha=0.5)
plt.colorbar(scatter1, ax=axes[0], label='Target')

scatter2 = axes[1].scatter(
    df['age'], df['target'],
    c=df['target'], cmap='coolwarm',
    alpha=0.7, edgecolors='black', linewidths=0.4, s=60
)
axes[1].set_title('Varsta vs Variabila Tinta', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Varsta (normalizata)', fontsize=12)
axes[1].set_ylabel('Progresia diabetului (target)', fontsize=12)
axes[1].grid(True, linestyle='--', alpha=0.5)
plt.colorbar(scatter2, ax=axes[1], label='Target')

plt.suptitle('BMI si Varsta in functie de Variabila Tinta', fontsize=15, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('scatter_bmi_varsta.png', dpi=150, bbox_inches='tight')
plt.show()

print("=== Corelatii cu variabila tinta ===")
print(f"  Corelatie BMI    - target : {df['bmi'].corr(df['target']):.4f}")
print(f"  Corelatie Varsta - target : {df['age'].corr(df['target']):.4f}")
print("\n  Graficul a fost salvat ca: scatter_bmi_varsta.png")"""

"""Ex.7"

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

diabetes = load_diabetes()
df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

X = df[['bmi']]
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse  = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2   = model.score(X_test, y_test)

print("=== Regresie Liniara Simpla (BMI) ===\n")
print(f"  Coeficient (panta)  : {model.coef_[0]:.4f}")
print(f"  Intercept           : {model.intercept_:.4f}")
print(f"\n  MSE                 : {mse:.4f}")
print(f"  RMSE                : {rmse:.4f}")
print(f"  R² Score            : {r2:.4f}")

print(f"\n  Exemple antrenare   : {X_train.shape[0]}")
print(f"  Exemple testare     : {X_test.shape[0]}")

x_line = np.linspace(X['bmi'].min(), X['bmi'].max(), 100).reshape(-1, 1)
y_line = model.predict(x_line)

plt.figure(figsize=(9, 6))

plt.scatter(X_train, y_train,
            color='steelblue', alpha=0.5, edgecolors='black',
            linewidths=0.4, s=60, label='Date antrenare')

plt.scatter(X_test, y_test,
            color='orange', alpha=0.8, edgecolors='black',
            linewidths=0.4, s=60, label='Date testare')

plt.scatter(X_test, y_pred,
            color='red', marker='x', s=60, linewidths=1.5, label='Predictii')

plt.plot(x_line, y_line,
         color='red', linewidth=2, label=f'Linie regresie (R²={r2:.2f})')

plt.title('Regresie Liniara Simpla — BMI vs Progresia Diabetului', fontsize=13, fontweight='bold')
plt.xlabel('BMI (normalizat)', fontsize=12)
plt.ylabel('Progresia diabetului (target)', fontsize=12)
plt.legend(fontsize=10)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('regresie_liniara_bmi.png', dpi=150)
plt.show()

print("\n  Graficul a fost salvat ca: regresie_liniara_bmi.png")"""

"Ex.8"

from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import pandas as pd
import numpy as np

diabetes = load_diabetes()
df = pd.DataFrame(diabetes.data, columns=diabetes.feature_names)
df['target'] = diabetes.target

X = df[['bmi', 'bp']]
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

mse  = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2   = model.score(X_test, y_test)

print("=== Regresie Liniara pe Doua Caracteristici (BMI + BP) ===\n")

print("  Coeficientii modelului:")
for feature, coef in zip(['bmi', 'bp'], model.coef_):
    print(f"    {feature:<5} : {coef:.4f}")

print(f"\n  Intercept           : {model.intercept_:.4f}")
print(f"\n  MSE                 : {mse:.4f}")
print(f"  RMSE                : {rmse:.4f}")
print(f"  R² Score            : {r2:.4f}")

print(f"\n  Exemple antrenare   : {X_train.shape[0]}")
print(f"  Exemple testare     : {X_test.shape[0]}")

print("\n=== Comparatie cu modelul simplu (doar BMI) ===\n")

model_simplu = LinearRegression()
model_simplu.fit(X_train[['bmi']], y_train)
r2_simplu = model_simplu.score(X_test[['bmi']], y_test)

print(f"  R² model simplu  (bmi)      : {r2_simplu:.4f}")
print(f"  R² model dublu   (bmi + bp) : {r2:.4f}")
print(f"  Imbunatatire R²             : +{(r2 - r2_simplu):.4f}")