from load_data import DataLoader

loader = DataLoader()

# npz一覧
print(loader.list_npz())

# force一覧
print(loader.list_force())

# npzを読み込む
npz = loader.load_npz("tabuchi_accuracy.npz")

print(npz.files)

# forceを全部読み込む
forces = loader.load_all_force()

print(forces.keys())

contacts = loader.get_contact_holds(frame=10)

print(contacts)

for key in npz.files:
    print(key, npz[key].shape)

frame = 60

print(npz["pred_rotmat"][frame].shape)
print(npz["pred_shape"][frame].shape)
print(npz["pred_trans"][frame].shape)

output = smpl_model(...)
print(output.joints.shape)
