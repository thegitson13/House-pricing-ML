from data import Data
from features import Data_processing
from search import Neighbor
from joblib import dump

data = Data()
apartments = data.load_data()
data_proc = Data_processing(apartments)
proc = data_proc.processing()
features = proc.fit_transform(apartments)
search = Neighbor(features)
search.train_neighbors()
position = 0
positions, distances = search.similar_neighbors(position=position)

dump({
    "preprocessor": proc,
    "search_model": search.search_model,
    "features": features,
    "apartments": apartments,
},
    "apartment-search.joblib",
)

