from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from pandas.api.types import is_numeric_dtype

class Data_processing:

    def __init__(self, housing_data):
        self.data = housing_data

    def processing(self):
        numeric = []
        categorical = []

        for col in self.data.columns:
            if col in ["id", "price_pln"]:
                continue

            if is_numeric_dtype(self.data[col]):
                numeric.append(col)
            else:
                categorical.append(col)

        numeric_transformer = make_pipeline(
            SimpleImputer(strategy='median'),
            StandardScaler()
        )

        categorical_transformer = make_pipeline(
            SimpleImputer(strategy='constant', fill_value='missing'),
            OneHotEncoder(handle_unknown='ignore', sparse_output=False)
        )

        preprocessor = ColumnTransformer([
            ("categorical", categorical_transformer, categorical),
            ("numerical", numeric_transformer, numeric)
        ])

        return preprocessor
        
