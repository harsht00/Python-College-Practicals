import numpy as np

# Simulate a small 5 x 5 grayscale image.
# Pixel values range from 0 (black) to 255 (white).
image = np.array([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250]
], dtype=np.uint8)

print("Original image:\n", image)

# Increase brightness while keeping values within 0..255.
brighter = np.clip(image.astype(int) + 40, 0, 255).astype(np.uint8)
print("\nBrighter image:\n", brighter)

# Crop the centre 3 x 3 region.
cropped = image[1:4, 1:4]
print("\nCentre crop:\n", cropped)

# Flip horizontally and vertically.
print("\nHorizontal flip:\n", np.fliplr(image))
print("\nVertical flip:\n", np.flipud(image))
