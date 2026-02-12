from PIL import Image

def binarize_image(input_path, output_path, threshold=128):
    """
    Converts any PNG to pure black and white (no gray).
    Threshold: 0-255. Higher = more black, Lower = more white.
    """
    try:
        # 1. Open the image
        img = Image.open(input_path)
        
        # 2. Convert to Grayscale ('L' mode)
        # This averages the RGB values into a single brightness value (0-255)
        gray_img = img.convert("L")
        
        # 3. Apply the threshold
        # 'p' represents the pixel value. If p > threshold, make it 255 (white), else 0 (black).
        bw_img = gray_img.point(lambda p: 255 if p > threshold else 0, mode='1')
        
        # 4. Save the result
        bw_img.save(output_path)
        print(f"Binarized image saved to: {output_path}")

    except Exception as e:
        print(f"Error: {e}")

# --- Example ---
if __name__ == "__main__":
    # You can adjust 'threshold' to get more or less detail.
    # 128 is the exact middle.
    binarize_image("input.png", "output_bw.png", threshold=128)


echo "# grpahics-toolkit" >> README.md
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/anzonathan/grpahics-toolkit.git
git push -u origin main