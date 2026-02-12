from PIL import Image

def make_monochrome(input_path, output_path, mode="black"):
    """
    Turns the visible shape in a PNG into solid black or white.
    Keeps the background transparent.
    """
    try:
        img = Image.open(input_path).convert("RGBA")
        pixels = img.load()

        # Set the target color based on preference
        target_rgb = (0, 0, 0) if mode.lower() == "black" else (255, 255, 255)

        for y in range(img.size[1]):
            for x in range(img.size[0]):
                r, g, b, a = pixels[x, y]
                
                # If the pixel isn't fully transparent, change its color
                if a > 0:
                    pixels[x, y] = (*target_rgb, a)

        img.save(output_path)
        print(f"Monochrome {mode} logo saved to: {output_path}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # To get a white logo:
    make_monochrome("logo.png", "logo_white.png", mode="white")
    
    # To get a black logo:
    make_monochrome("logo.png", "logo_black.png", mode="black")