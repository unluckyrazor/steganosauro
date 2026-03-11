from PIL import Image

def decode_image(image_path):
    img = Image.open(image_path)

    binary_data = ""
    for pixel in img.get_flattened_data():
        for color in pixel[:3]:
            binary_data += str(color & 1)

    # Split into bytes
    bytes_list = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]

    message = ""
    for byte in bytes_list:
        if byte == "00000000":  # delimiter
            break
        message += chr(int(byte, 2))

    print("Decoded message:", message)

decode_image("encoded.png")