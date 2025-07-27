import os
import argparse
from PIL import Image
import numpy as np
from image_encryptor import ImageEncryptor

def create_test_image(output_path, size=(300, 200)):
    """
    Create a simple test image with a gradient pattern.
    
    Args:
        output_path: Path to save the test image
        size: Size of the test image (width, height)
    """
    # Create a new RGB image with a gradient
    width, height = size
    img = Image.new('RGB', (width, height), color='black')
    pixels = img.load()
    
    # Create a simple gradient pattern
    for x in range(width):
        for y in range(height):
            r = int(255 * x / width)
            g = int(255 * y / height)
            b = int(255 * (x + y) / (width + height))
            pixels[x, y] = (r, g, b)
    
    # Save the image
    img.save(output_path)
    print(f"Created test image: {output_path}")
    return output_path

def demonstrate_encryption_methods(input_image):
    """
    Demonstrate all encryption methods on the input image.
    
    Args:
        input_image: Path to the input image
    """
    # Create output directory if it doesn't exist
    output_dir = "encrypted_samples"
    os.makedirs(output_dir, exist_ok=True)
    
    # Base filename without extension
    base_name = os.path.splitext(os.path.basename(input_image))[0]
    
    # 1. RGB Channel Swapping
    patterns = ['BGR', 'GRB', 'BRG']
    for pattern in patterns:
        output_path = os.path.join(output_dir, f"{base_name}_swap_{pattern}.png")
        encryptor = ImageEncryptor(input_image)
        encryptor.swap_rgb_channels(pattern)
        encryptor.save_image(output_path)
    
    # 2. Mathematical Operations
    operations = [('add', 50), ('subtract', 50), ('xor', 127), ('multiply', 2)]
    for op, val in operations:
        output_path = os.path.join(output_dir, f"{base_name}_math_{op}_{val}.png")
        encryptor = ImageEncryptor(input_image)
        encryptor.apply_math_operation(op, val)
        encryptor.save_image(output_path)
    
    # 3. Pixel Shuffling
    seeds = [42, 123, 999]
    for seed in seeds:
        # Encrypt with shuffling
        output_path = os.path.join(output_dir, f"{base_name}_shuffle_{seed}.png")
        encryptor = ImageEncryptor(input_image)
        encryptor.pixel_shuffle(seed)
        encryptor.save_image(output_path)
        
        # Decrypt with unshuffling
        decrypt_path = os.path.join(output_dir, f"{base_name}_unshuffle_{seed}.png")
        decryptor = ImageEncryptor(output_path)
        decryptor.pixel_unshuffle(seed)
        decryptor.save_image(decrypt_path)

def main():
    parser = argparse.ArgumentParser(description='Test Image Encryption Tool')
    parser.add_argument('--create-test', action='store_true', 
                        help='Create a test image instead of using an existing one')
    parser.add_argument('--input', default='test_image.png', 
                        help='Input image path (used if --create-test is not specified)')
    
    args = parser.parse_args()
    
    # Determine the input image
    if args.create_test:
        input_image = create_test_image('test_image.png')
    else:
        input_image = args.input
        if not os.path.exists(input_image):
            print(f"Error: Input image '{input_image}' not found.")
            print("Use --create-test to generate a test image.")
            return
    
    # Demonstrate all encryption methods
    demonstrate_encryption_methods(input_image)
    print("\nAll encryption methods demonstrated. Check the 'encrypted_samples' directory.")

if __name__ == '__main__':
    main()