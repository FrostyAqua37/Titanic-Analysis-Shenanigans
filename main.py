import pandas as pd
import numpy as np

titanic_data = pd.read_csv('titanic.csv')
titanic_data.drop(['name', 'ticketno', 'sibsp', 'parch'], axis=1, inplace=True)

titanic_data[['gender', 'class', 'embarked', 'country', 'survived', 'fare']] = titanic_data[['gender', 'class', 'embarked', 'country', 'survived', 'fare']].fillna('')
titanic_data['age'] = titanic_data['age'].fillna(0)

titanic_data['gender'] = titanic_data['gender'].apply(lambda x: x.capitalize())
titanic_data['class'] = titanic_data['class'].apply(lambda x: x.title() if x[0].isalpha() else x)

titanic_data['country'] = titanic_data['country'].str.replace(r'\s+\([^()]*\)$', '', regex=True)

titanic_data['fare'] = titanic_data['fare'].apply(lambda x: round(x, 2) if x != '' else x)
titanic_data['age'] = titanic_data['age'].apply(lambda x: '{0:.1f}'.format(x))


titanic_data['survived'] = titanic_data['survived'].apply(lambda x: x.title())

#print(titanic_data)
print(titanic_data.head(500).to_string())

#titanic_data.to_csv('Fully_cleaned_titanic.csv', index=True)
#print(titanic_data.info())