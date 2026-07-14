import pickle

def save_pickle(obj, path):
    """
    Save Python object as pickle.
    """
    with open(path, "wb") as f:
        pickle.dump(obj, f)

def load_pickle(path):
    """
    Load pickle file.
    """
    with open(path, "rb") as f:
        return pickle.load(f)