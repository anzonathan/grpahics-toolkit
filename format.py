import cairosvg
import os

def convert_svg_to_png(input_path, output_path):
    try:
        cairosvg.svg2png(url=input_path, write_to=output_path)
        print(f"✅ Success: {input_path} -> {output_path}")
    except Exception as e:
        print(f"❌ Error converting {input_path}: {e}")

# Example Usage
if __name__ == "__main__":
    # Convert a single file
    convert_svg_to_png('logo.svg', 'logo.png')
    
    # Optional: Batch convert a directory
    # for file in os.listdir('.'):
    #     if file.endswith('.svg'):
    #         convert_svg_to_png(file, file.replace('.svg', '.png'))