from src.commun import decouper

X, Xtest, y, ytest, effectifs = decouper()
print('Découpage :', len(X), 'train /', len(Xtest), 'test')
print('Variables utilisées :', X.columns.tolist())
print('Premières lignes :')
print(X.head().to_string())
print('Types :', X.dtypes.to_dict())
assert X.shape == (4437, 8)
assert Xtest.shape == (1480, 8)
assert all(str(t) == 'float64' for t in X.dtypes)
