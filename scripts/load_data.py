from pathlib import Path
import numpy as np

class OnlineHMRLoader:

    def __init__(self, data_dir="../data/npz"):
        self.data_dir = Path(data_dir)

    def list_files(self):
        return sorted(self.data_dir.glob("*.npz"))

    def load(self, filename):
        return np.load(self.data_dir / filename)