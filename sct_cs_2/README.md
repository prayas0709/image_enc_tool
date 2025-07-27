# Simple Image Encryption Tool

This is a simple image encryption tool that uses pixel manipulation techniques to encrypt and decrypt images. The tool supports various operations like swapping RGB channels, applying mathematical operations to pixel values, and shuffling pixels.

## Features

- **RGB Channel Swapping**: Rearrange the RGB channels of an image (e.g., BGR, GRB, etc.)
- **Mathematical Operations**: Apply basic mathematical operations (add, subtract, XOR, multiply) to each pixel value
- **Pixel Shuffling**: Randomly rearrange pixels using a seeded random generator
- **Pixel Unshuffling**: Reverse the pixel shuffling operation using the same seed

## Requirements

- Python 3.6 or higher
- Pillow (PIL Fork)
- NumPy

## Installation

1. Make sure you have Python installed on your system
2. Install the required packages:

```bash
pip install pillow numpy
```

## Usage

### Basic Usage

```bash
python image_encryptor.py input_image.jpg output_image.jpg [options]
```

### Options

- `--method`: Encryption method to use (swap, math, shuffle, unshuffle)
- `--pattern`: Channel swap pattern for the 'swap' method (default: BGR)
- `--operation`: Mathematical operation for the 'math' method (add, subtract, xor, multiply)
- `--value`: Value to use in the mathematical operation (default: 50)
- `--seed`: Random seed for shuffle/unshuffle methods (default: 42)

### Examples

#### Swap RGB Channels

```bash
python image_encryptor.py input.jpg output.jpg --method swap --pattern BGR
```

This will swap the RGB channels to BGR order.

#### Apply XOR Operation

```bash
python image_encryptor.py input.jpg output.jpg --method math --operation xor --value 50
```

This will XOR each pixel value with 50.

#### Shuffle Pixels

```bash
python image_encryptor.py input.jpg output.jpg --method shuffle --seed 123
```

This will randomly shuffle the pixels using seed 123.

#### Unshuffle Pixels

```bash
python image_encryptor.py input.jpg output.jpg --method unshuffle --seed 123
```

This will reverse the shuffling operation using the same seed (123).

## How It Works

### RGB Channel Swapping

This method rearranges the order of the RGB color channels in each pixel. For example, if the original pixel has values (R=100, G=150, B=200), swapping to BGR would result in (B=200, G=150, R=100).

### Mathematical Operations

These methods apply a mathematical operation to each pixel value:

- **Add**: Adds a value to each pixel component (R, G, B)
- **Subtract**: Subtracts a value from each pixel component
- **XOR**: Performs a bitwise XOR operation on each pixel component
- **Multiply**: Multiplies each pixel component by a value

All operations are performed modulo 256 to ensure values stay within the valid range (0-255).

### Pixel Shuffling

This method randomly rearranges all pixels in the image using a seeded random number generator. The same seed can be used to reverse the process.

## Security Considerations

This tool is designed for educational purposes and simple image obfuscation. It is not intended for securing highly sensitive information. The encryption methods used are relatively simple and can be broken with sufficient effort.

For stronger security, consider using established encryption algorithms and libraries.

## License

This project is licensed under the MIT License - see the LICENSE file for details.