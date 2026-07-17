print("Hello Hold Optimization")

from load_data import OnlineHMRLoader

loader = OnlineHMRLoader()

files = loader.list_files()

for i, file in enumerate(files):
    print(f"{i}: {file.name}")

index = int(input("読み込む番号を入力してください: "))

data = loader.load(files[index].name)

print(data["pred_pose"].shape)