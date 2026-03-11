from PIL import Image
import random
def message_to_binary(message):
    list = []
    for i in message:
        bin = format(ord(i), '08b')
        list += bin
    result = ''.join(list)
    return result

def encode_image(input_image, output_image, secret_message):
    img = Image.open(input_image)
   
    binary_message = message_to_binary(secret_message) + '00000000'  # delimiter
    
    data = iter(img.get_flattened_data())
    
    new_pixels = []

    for i in range(0, int(len(binary_message)), 3):
        pixels = list(next(data))

        for j in range(3):
            if i + j < len(binary_message):
                pixels[j] = pixels[j] & ~1| int(binary_message[i + j])

        new_pixels.append(tuple(pixels))

    # Add remaining pixels unchanged
    new_pixels.extend(list(data))
    

    img.putdata(new_pixels)
    img.save(output_image)
    print("Message encoded successfully!")

    # Genera una stringa di bit per un'immagine 1080x1920 a 3 bit
total_bits = 1080 * 500
# Genera una stringa di '0' e '1' casuali (o usa '0' * total_bits per una stringa vuota)

bit_string = ''.join(random.choice('01') for a in range(total_bits))
print (bit_string)

encode_image("sample.png", "encoded.png", bit_string)   