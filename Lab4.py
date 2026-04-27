"""Ex.1"

import pandas as pd

df = pd.read_csv("data.csv")

pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", None)

print(f"Dimensiune: {df.shape[0]} randuri x {df.shape[1]} coloane")
print()
print(df.to_string())"""

"""Ex.2"

import pandas as pd

df = pd.read_csv('data.csv')

rezultat = df[df['Age'] > 40].head(10)

print(rezultat)"""

"""Ex.3"

import pandas as pd

df = pd.read_csv('data.csv')

rezultat = df[(df['Overall'] >= 85) & (df['Age'] < 25)]

print(rezultat)"""

"""Ex.4"

import pandas as pd

df = pd.read_csv('data.csv')

rezultat = df.sort_values(by='Skill Moves', ascending=False)

print(rezultat)"""

"""Ex.5"

import pandas as pd

df = pd.read_csv('data.csv')

df['Contract Valid Until'] = pd.to_numeric(df['Contract Valid Until'], errors='coerce')
rezultat = df[df['Contract Valid Until'] <= 2021]

print(rezultat)"""

"""Ex.6"

import pandas as pd

df = pd.read_csv('data.csv')

randuri, coloane = df.shape
jucatori_unici = df['ID'].nunique()

print(f"Randuri: {randuri}, Coloane: {coloane}")
print(f"Jucatori unici: {jucatori_unici}")"""

"""Ex.7"

import pandas as pd

df = pd.read_csv('data.csv')

top_5_nationalitati = df['Nationality'].value_counts().head(5)
cea_mai_frecventa = top_5_nationalitati.index[0]

print(f"Cea mai frecventa nationalitate: {cea_mai_frecventa}")
print("Top 5 nationalitati:")
print(top_5_nationalitati)"""

"""Ex.8"

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data.csv')

top_5_nationalitati = df['Nationality'].value_counts().head(5)

plt.pie(top_5_nationalitati, labels=top_5_nationalitati.index, autopct='%1.1f%%', startangle=140)
plt.title('Top 5 Nationalitati')
plt.axis('equal')

plt.show()"""

"""Ex.9"

import pandas as pd

df = pd.read_csv('data.csv')

rezultat = df.groupby('Nationality')[['SprintSpeed', 'Acceleration']].mean()

print(rezultat)"""

"""Ex.10"

import pandas as pd

df = pd.read_csv('data.csv')

df['Position'] = df['Position'].fillna('Unknown')

print(df['Position'])"""

"""Ex.11"

import pandas as pd

df = pd.read_csv('data.csv')

club_medie_overall = df.groupby('Club')['Overall'].mean()
cea_mai_mare_medie = club_medie_overall.idxmax()
valoare_medie = club_medie_overall.max()

print(f"Clubul cu cea mai mare medie de Overall: {cea_mai_mare_medie} ({valoare_medie})")"""

"""Ex.12"

import pandas as pd

df = pd.read_csv('data.csv')

def convert_currency(value):
    if isinstance(value, str):
        value = value.replace('€', '')
        if 'M' in value:
            return float(value.replace('M', '')) * 1000000
        elif 'K' in value:
            return float(value.replace('K', '')) * 1000
        return float(value)
    return 0

df['Value_Numeric'] = df['Value'].apply(convert_currency)
df['Wage_Numeric'] = df['Wage'].apply(convert_currency)

numar_jucatori = len(df[df['Value_Numeric'] > df['Wage_Numeric']])

print(numar_jucatori)"""

"""Ex.13"

import pandas as pd

df = pd.read_csv('data.csv')

def convert_currency(value):
    if isinstance(value, str):
        value = value.replace('€', '')
        if 'M' in value:
            return float(value.replace('M', '')) * 1000000
        elif 'K' in value:
            return float(value.replace('K', '')) * 1000
        try:
            return float(value)
        except ValueError:
            return 0
    return 0

df['Value_Numeric'] = df['Value'].apply(convert_currency)
df['Wage_Numeric'] = df['Wage'].apply(convert_currency)

df['is_underpaid'] = df['Wage_Numeric'] < (df['Value_Numeric'] / 100)

print(df[['Name', 'Wage', 'Value', 'is_underpaid']])"""

"""Ex.14"

import pandas as pd

df = pd.read_csv('data.csv')

df['Overall'] = pd.to_numeric(df['Overall'], errors='coerce')
df['Potential'] = pd.to_numeric(df['Potential'], errors='coerce')
df['SprintSpeed'] = pd.to_numeric(df['SprintSpeed'], errors='coerce')

df['Score'] = (0.4 * df['Overall']) + (0.4 * df['Potential']) + (0.2 * df['SprintSpeed'])

print(df[['Name', 'Overall', 'Potential', 'SprintSpeed', 'Score']])"""

"""Ex.15"

import pandas as pd

df = pd.read_csv('data.csv')

df['Overall'] = pd.to_numeric(df['Overall'], errors='coerce')
df['Potential'] = pd.to_numeric(df['Potential'], errors='coerce')
df['SprintSpeed'] = pd.to_numeric(df['SprintSpeed'], errors='coerce')

df['Score'] = (0.4 * df['Overall']) + (0.4 * df['Potential']) + (0.2 * df['SprintSpeed'])

print(df[['Name', 'Overall', 'Potential', 'SprintSpeed', 'Score']])"""

"Ex.16"

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv('data.csv')

def convert_currency(value):
    if isinstance(value, str):
        value = value.replace('€', '')
        if 'M' in value:
            return float(value.replace('M', '')) * 1000000
        elif 'K' in value:
            return float(value.replace('K', '')) * 1000
        try:
            return float(value)
        except ValueError:
            return 0
    return 0

df['Value_Numeric'] = df['Value'].apply(convert_currency)

sns.scatterplot(data=df, x='Overall', y='Value_Numeric', hue='Age', palette='viridis')
plt.title('Relatia dintre Overall si Valoarea de Piata')
plt.xlabel('Overall Rating')
plt.ylabel('Valoare (Euro)')

plt.savefig('scatterplot_fifa.png')