import os

# ================== 必改路径 ==================
trainer_path = "/home/xujiayi/Projects/CompGS/Train.py"
gpcc_codec_path = "/home/xujiayi/mpeg-pcc-tmc13/build/tmc3/tmc3"

dataset_root = "/home/xujiayi/datasets/tandt_db/TanksAndTemples/Train"
experiments_root = "/home/xujiayi/experiments/CompGS"
config_path = "/home/xujiayi/Projects/CompGS/Configs/TanksAndTemples.yaml"

scene_name = "Truck"
image_folder = "images"

num_experiments = 1  # 先跑 1 次就好

# =================================================

if __name__ == "__main__":
    os.makedirs(experiments_root, exist_ok=True)

    experiment_folder = os.path.join(experiments_root, scene_name)
    os.makedirs(experiment_folder, exist_ok=True)

    cmd = (
        f"python {trainer_path} "
        f"--config {config_path} "
        f"--root {os.path.join(dataset_root, scene_name)} "
        f"--image_folder {image_folder} "
        f"--save_directory {experiment_folder} "
        f"--gpcc_codec_path {gpcc_codec_path} "
        f"--lambda_weight 0.001"
    )

    print("Running command:")
    print(cmd)

    os.system(cmd)
