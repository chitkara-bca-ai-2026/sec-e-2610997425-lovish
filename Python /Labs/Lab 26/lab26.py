import numpy as np

print("=========================================")
print("        IMAGE DATA PROCESSING TOOL")
print("=========================================\n")

pixels = np.arange(10, 161, 10).reshape(4, 4)

print("--- 1. Original 4x4 Pixel Grid ---")
print(pixels)
print("Shape      :", pixels.shape)
print("Dimensions :", pixels.ndim)

print("\n--- 2. Pixel Indexing ---")
print("Top-left pixel [0, 0]  :", pixels[0, 0])
print("Bottom-right   [-1, -1]:", pixels[-1, -1])

r = int(input("Enter row index (0-3) to inspect    : "))
c = int(input("Enter column index (0-3) to inspect : "))

if 0 <= r <= 3 and 0 <= c <= 3:
    print("Pixel at (" + str(r) + ", " + str(c) + ") =", pixels[r, c])
else:
    print("Invalid coordinates! Please enter values between 0 and 3.")

print("\n--- 3. Slicing & Cropping ---")
col_idx = int(input("Enter column index (0-3) to extract full column: "))

if 0 <= col_idx <= 3:
    print("Column " + str(col_idx) + " pixels:", pixels[:, col_idx])
else:
    print("Invalid column index!")

crop = pixels[:2, :2].copy()
print("\nCropped Top-Left 2x2 Region:")
print(crop)

add_val = int(input("Enter brightness value to add to cropped patch (e.g., 25): "))
bright_crop = crop + add_val

print("Brightened Crop:")
print(bright_crop)
print("Original Image Top-Left [0, 0] Still Unchanged:", pixels[0, 0])

print("\n--- 4. Reshaping & Orientation ---")
reshaped_grid = pixels.reshape(2, 8)
print("Reshaped (2x8):")
print(reshaped_grid)

transposed_grid = pixels.T
print("Transposed (.T):")
print(transposed_grid)

flat_pixels = pixels.flatten()
print("Flattened Back to 1D:", flat_pixels)
print("Flattened Shape     :", flat_pixels.shape)
print("=========================================")
