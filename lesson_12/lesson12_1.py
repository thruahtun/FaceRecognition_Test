import torch
import torch.nn as nn
from torchvision import models

model = models.resnet50(
    weights = models.ResNet50_Weights.DEFAULT
)

model.fc = nn.Identity()
model.eval()

print(model)
