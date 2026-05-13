import torch
import albumentations as A
from albumentations.pytorch import ToTensorV2
import numpy as np

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
TRAIN_DIR = "data/mCTA2CTP/train"
VAL_DIR = "data/mCTA2CTP/val"
LEARNING_RATE = 2e-4
BATCH_SIZE = 16
NUM_WORKERS = 4
IMAGE_SIZE = 256
CHANNELS_IMG = 4
L1_LAMBDA = 100
LAMBDA_GP = 10
NUM_EPOCHS = 400
LOAD_MODEL = False
SAVE_MODEL = False
CHECKPOINT_DISC = "disc.pth.tar"
CHECKPOINT_GEN = "gen.pth.tar"

both_transform = A.Compose(
    [A.Resize(width=256, height=256),], additional_targets={"image0": "image"},
)

def jitter_rgb(image,**kwargs):
    # 将图像从RGBA转换为RGB
    image_rgb = image[:, :, :3]

    # 应用ColorJitter
    jitter = A.ColorJitter(p=0.2)
    image_rgb = jitter(image=image_rgb)["image"]

    # 将A通道添加回去
    image_a = image[:, :, 3:]
    image = np.concatenate([image_rgb, image_a], axis=2)

    return image

transform_only_input = A.Compose(
    [
        A.HorizontalFlip(p=0.5),
        A.Lambda(image=jitter_rgb),
        #A.Normalize(mean=[0.5, 0.5, 0.5, 0.5], std=[0.5, 0.5, 0.5, 0.5], max_pixel_value=255.0,),
        #归一化：x = (x / max_pixel_value - mean) / std
        A.Normalize(mean=[0,0,0,0], std=[1,1,1,1], max_pixel_value=255.0,),
        ToTensorV2(),
    ]
)

transform_only_mask = A.Compose(
    [
        A.Normalize(mean=[0], std=[1], max_pixel_value=255.0,),
        ToTensorV2(),
    ]
)
