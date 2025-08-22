"""
Image Encryption Tool - Pixel Manipulation
------------------------------------------
A Python tool that encrypts and decrypts images by:
- Swapping pixel values in pairs, or
- Applying XOR operation with a key to each pixel.

Dependencies:
- pillow library for image processing.
  Install using: pip install pillow

Usage:
Run the script and follow prompts to provide:
- Image file path (supports PNG/JPEG).
- Method: 'swap' for pixel swapping, 'xor' for XOR encryption.
- If XOR selected, enter a key (0-255).

Outputs:
- encrypted_image.png: The encrypted output image.
- decrypted_image.png: The decrypted image (restored original).
"""

from PIL import Image

def swap_pixels(pixels):
    swapped = pixels.copy()
    for i in range(0, len(swapped)-1, 2):
        swapped[i], swapped[i+1] = swapped[i+1], swapped[i]
    return swapped

def xor_pixels(pixels, key):
    return [tuple(channel ^ key for channel in pixel) for pixel in pixels]

def encrypt_image(image_path, key=123, method='swap'):
    image = Image.open(image_path)
    pixels = list(image.getdata())

    if method == 'swap':
        new_pixels = swap_pixels(pixels)
    elif method == 'xor':
        new_pixels = xor_pixels(pixels, key)
    else:
        raise ValueError("Invalid method. Use 'swap' or 'xor'.")

    enc_img = Image.new(image.mode, image.size)
    enc_img.putdata(new_pixels)
    enc_img.save('encrypted_image.png')
    print("Image encrypted and saved as 'encrypted_image.png'")

def decrypt_image(image_path, key=123, method='swap'):
    image = Image.open(image_path)
    pixels = list(image.getdata())

    if method == 'swap':
        new_pixels = swap_pixels(pixels)
    elif method == 'xor':
        new_pixels = xor_pixels(pixels, key)
    else:
        raise ValueError("Invalid method. Use 'swap' or 'xor'.")

    dec_img = Image.new(image.mode, image.size)
    dec_img.putdata(new_pixels)
    dec_img.save('decrypted_image.png')
    print("Image decrypted and saved as 'decrypted_image.png'")

if __name__ == "__main__":
    image_path = input("Enter image file path (PNG/JPEG): ")
    method = input("Enter method ('swap' or 'xor'): ").lower()
    key = 123
    if method == 'xor':
        key = int(input("Enter XOR key (0-255): "))

    encrypt_image(image_path, key, method)
    decrypt_image('encrypted_image.png', key, method)
