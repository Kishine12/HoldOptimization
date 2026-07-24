from pathlib import Path
import numpy as np
import pandas as pd


class DataLoader:
#データ読み込み
    def __init__(self, data_root="../data"):

        self.data_root = Path(data_root)

        self.npz_dir = self.data_root / "npz"
        self.force_dir = self.data_root / "force"
        self.hold_dir = self.data_root / "hold"

        self.force_data = self.load_all_force()
#ファイル一覧の取得
    def list_npz(self):
        return sorted(self.npz_dir.glob("*.npz"))

    def list_force(self):
        return sorted(self.force_dir.glob("*.csv"))

    def list_hold(self):
        return sorted(self.hold_dir.glob("*.csv"))

#npzの読み込み
    def load_npz(self, filename):

        path = self.npz_dir / filename

        return np.load(path)
#forceの読み込み
    def load_force(self, filename):

        path = self.force_dir / filename

        return pd.read_csv(path)
#holdの読み込み
    def load_hold(self, filename):

        path = self.hold_dir / filename

        return pd.read_csv(path)

#ホールドごとにリスト化
    def load_all_force(self):

        force_data = {}

        for file in self.list_force():

            df = pd.read_csv(file)

            df["Force"] = np.sqrt(
                df["fx"]**2 +
                df["fy"]**2 +
                df["fz"]**2
            )

            force_data[file.stem] = df

        return force_data
    
    def get_contact_holds(self, frame, threshold = 10):

        contacts = []

        forces = self.load_all_force()

        for hold_name, df in forces.items():
            if frame < 0 or frame >= len(df):
                continue

            if df.loc[frame, "Force"] > threshold:
                contacts.append(hold_name)
        
        return(contacts)