from PIL import Image

def encrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]

            pixels[i, j] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    encrypted_path = "encrypted_image.png"
    img.save(encrypted_path)
    print(f"Encrypted image saved as {encrypted_path}")


def decrypt_image(image_path, key):
    img = Image.open(image_path)
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]

            pixels[i, j] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    decrypted_path = "decrypted_image.png"
    img.save(decrypted_path)
    print(f"Decrypted image saved as {decrypted_path}")


print("=== Image Encryption Tool ===")
choice = input("Type 'e' to encrypt or 'd' to decrypt: ")
image_path = input("Enter image path: ")
key = int(input("Enter secret key value: "))

if choice.lower() == 'e':
    encrypt_image(image_path, key)
elif choice.lower() == 'd':
    decrypt_image(image_path, key)
else:
    print("Invalid choice!")
