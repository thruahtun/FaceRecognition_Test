from PIL import Image
from torchvision import models

import torch

model = models.resnet50(
    weights=models.ResNet50_Weights.DEFAULT
)

weights = models.ResNet50_Weights.DEFAULT

preprocess = weights.transforms()

image = Image.open("images/face_test.jpg").convert("RGB")

image = preprocess(image)
image = image.unsqueeze(0)

with torch.no_grad():
    feature = model(image)

print(feature.shape)