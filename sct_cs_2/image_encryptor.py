import os
import sys
import argparse
from PIL import Image
import numpy as np
from typing import Callable, Tuple

class ImageEncryptor:
    """
    A simple image encryption tool that uses pixel manipulation techniques
    to encrypt and decrypt images.
    """
    
    def __init__(self, image_path: str):
        """
        Initialize the encryptor with an image path.
        
        Args:
            image_path: Path to the image file
        """
        self.image_path = image_path
        self.original_image = None
        self.encrypted_image = None
        self.load_image()
    
    def load_image(self):
        """
        Load the image from the specified path.
        """
        try:
            self.original_image = Image.open(self.image_path)
            print(f"Loaded image: {self.image_path}")
            print(f"Image size: {self.original_image.size}")
            print(f"Image mode: {self.original_image.mode}")
        except Exception as e:
            print(f"Error loading image: {e}")
            sys.exit(1)
    
    def save_image(self, output_path: str):
        """
        Save the encrypted/decrypted image to the specified path.
        
        Args:
            output_path: Path to save the processed image
        """
        if self.encrypted_image is None:
            print("No encrypted image to save. Please encrypt an image first.")
            return False
        
        try:
            self.encrypted_image.save(output_path)
            print(f"Saved processed image to: {output_path}")
            return True
        except Exception as e:
            print(f"Error saving image: {e}")
            return False
    
    def swap_rgb_channels(self, pattern: str = 'BGR'):
        """
        Swap RGB channels according to the specified pattern.
        
        Args:
            pattern: A string specifying the new channel order (e.g., 'BGR', 'GRB', etc.)
        """
        if self.original_image.mode != 'RGB':
            # Convert to RGB if not already
            self.original_image = self.original_image.convert('RGB')
        
        # Convert image to numpy array for easier manipulation
        img_array = np.array(self.original_image)
        
        # Create a mapping from pattern to indices
        channel_map = {'R': 0, 'G': 1, 'B': 2}
        new_order = [channel_map[c.upper()] for c in pattern]
        
        # Reorder the channels
        swapped_array = img_array[:, :, new_order]
        
        # Convert back to PIL Image
        self.encrypted_image = Image.fromarray(swapped_array)
        print(f"Applied RGB channel swapping with pattern: {pattern}")
        return self.encrypted_image
    
    def apply_math_operation(self, operation: str, value: int):
        """
        Apply a mathematical operation to each pixel value.
        
        Args:
            operation: The operation to apply ('add', 'subtract', 'xor', 'multiply')
            value: The value to use in the operation
        """
        if self.original_image.mode != 'RGB':
            # Convert to RGB if not already
            self.original_image = self.original_image.convert('RGB')
        
        # Convert image to numpy array for easier manipulation
        img_array = np.array(self.original_image)
        
        # Apply the selected operation
        if operation == 'add':
            # Use numpy's modular arithmetic to handle overflow correctly
            modified_array = np.add(img_array, value, dtype=np.uint8)
        elif operation == 'subtract':
            modified_array = np.subtract(img_array, value, dtype=np.uint8)
        elif operation == 'xor':
            modified_array = np.bitwise_xor(img_array, value, dtype=np.uint8)
        elif operation == 'multiply':
            # Use numpy's modular arithmetic to handle overflow correctly
            modified_array = np.multiply(img_array, value, dtype=np.uint8)
        else:
            print(f"Unknown operation: {operation}")
            return None
        
        # Convert back to PIL Image
        self.encrypted_image = Image.fromarray(modified_array.astype(np.uint8))
        print(f"Applied {operation} operation with value {value}")
        return self.encrypted_image
    
    def pixel_shuffle(self, seed: int = 42):
        """
        Shuffle pixels using a seeded random generator.
        This is a more complex encryption that rearranges pixels.
        
        Args:
            seed: Random seed for reproducibility
        """
        if self.original_image.mode != 'RGB':
            # Convert to RGB if not already
            self.original_image = self.original_image.convert('RGB')
        
        # Convert image to numpy array
        img_array = np.array(self.original_image)
        height, width, _ = img_array.shape
        
        # Flatten the image to 1D for shuffling
        flat_img = img_array.reshape(-1, 3)
        
        # Set the random seed for reproducibility
        np.random.seed(seed)
        
        # Generate shuffle indices
        indices = np.arange(flat_img.shape[0])
        np.random.shuffle(indices)
        
        # Shuffle the pixels
        shuffled_img = flat_img[indices]
        
        # Reshape back to original dimensions
        shuffled_array = shuffled_img.reshape(height, width, 3)
        
        # Convert back to PIL Image
        self.encrypted_image = Image.fromarray(shuffled_array)
        print(f"Applied pixel shuffling with seed: {seed}")
        return self.encrypted_image
    
    def pixel_unshuffle(self, seed: int = 42):
        """
        Reverse the pixel shuffle operation.
        
        Args:
            seed: The same random seed used for shuffling
        """
        if self.original_image.mode != 'RGB':
            # Convert to RGB if not already
            self.original_image = self.original_image.convert('RGB')
        
        # Convert image to numpy array
        img_array = np.array(self.original_image)
        height, width, _ = img_array.shape
        
        # Flatten the image to 1D
        flat_img = img_array.reshape(-1, 3)
        
        # Set the random seed for reproducibility
        np.random.seed(seed)
        
        # Generate the same shuffle indices
        indices = np.arange(flat_img.shape[0])
        np.random.shuffle(indices)
        
        # Create an array to hold the unshuffled pixels
        unshuffled_img = np.zeros_like(flat_img)
        
        # Unshuffle the pixels
        for i, idx in enumerate(indices):
            unshuffled_img[idx] = flat_img[i]
        
        # Reshape back to original dimensions
        unshuffled_array = unshuffled_img.reshape(height, width, 3)
        
        # Convert back to PIL Image
        self.encrypted_image = Image.fromarray(unshuffled_array)
        print(f"Applied pixel unshuffling with seed: {seed}")
        return self.encrypted_image


def main():
    parser = argparse.ArgumentParser(description='Simple Image Encryption Tool')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('output', help='Output image path')
    parser.add_argument('--method', choices=['swap', 'math', 'shuffle', 'unshuffle'], 
                        default='swap', help='Encryption method')
    parser.add_argument('--pattern', default='BGR', help='Channel swap pattern (for swap method)')
    parser.add_argument('--operation', choices=['add', 'subtract', 'xor', 'multiply'], 
                        default='xor', help='Math operation (for math method)')
    parser.add_argument('--value', type=int, default=50, help='Value for math operation')
    parser.add_argument('--seed', type=int, default=42, help='Random seed for shuffle/unshuffle')
    
    args = parser.parse_args()
    
    # Create encryptor instance
    encryptor = ImageEncryptor(args.input)
    
    # Apply the selected method
    if args.method == 'swap':
        encryptor.swap_rgb_channels(args.pattern)
    elif args.method == 'math':
        encryptor.apply_math_operation(args.operation, args.value)
    elif args.method == 'shuffle':
        encryptor.pixel_shuffle(args.seed)
    elif args.method == 'unshuffle':
        encryptor.pixel_unshuffle(args.seed)
    
    # Save the result
    encryptor.save_image(args.output)


if __name__ == '__main__':
    main()