import numpy as np
import torch
import os
from handwriting_synthesis.sampling import HandwritingSynthesizer

# 1. Setup
model_path = os.path.join(os.getcwd(), 'checkpoints', 'Epoch_46')
device = torch.device("cpu")
output_path = "test_output.png" # Where we will save the image

print(f"Loading model from: {model_path}...")

try:
    # Load with bias=1.0 (Neatness)
    synthesizer = HandwritingSynthesizer.load(model_path, device, 1.0)
    print("Model loaded successfully!")

    # 2. Dream Text
    text = "Top 1 Percent"
    print(f"Generating handwriting for: '{text}'...")

    # 3. The Magic Command
    # This generates the strokes AND saves them as an image
    synthesizer.generate_handwriting(text, output_path, thickness=2)
    
    print(f"\nSUCCESS! Image saved to: {os.path.abspath(output_path)}")
    print("Open this file to see your AI's handwriting!")

except Exception as e:
    print(f"Error: {e}")