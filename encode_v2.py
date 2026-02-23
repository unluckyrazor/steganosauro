import numpy as np
from PIL import Image
from scipy.fftpack import dct, idct
from dct_utils import dct2, idct2, message_to_binary

# ---------- Encoder ----------
def encode_dct(input_image, output_image, secret_message):
    img = Image.open(input_image).convert('L')  # grayscale
    img_array = np.array(img, dtype=float)

    binary = message_to_binary(secret_message) + "00000000"
    bit_index = 0

    h, w = img_array.shape

    for row in range(0, h, 8):
        for col in range(0, w, 8):

            if bit_index >= len(binary):
                break

            block = img_array[row:row+8, col:col+8]

            if block.shape != (8, 8):
                continue

            dct_block = dct2(block)

            r, c = 1, 2
            Q = 5  # Quantization factor
            bit = int(binary[bit_index])

            coeff = dct_block[r, c]
            base = round(coeff / Q) * Q

            # if abs(coeff) < 10:
             #   continue
            if bit == 0:
                if int(base / Q) % 2 != 0:
                    base += Q
            else:
                if int(base / Q) % 2 == 0:
                        base += Q

            dct_block[r, c] = base
            print("bit:", bit, "after:", dct_block[r, c])
            img_array[row:row+8, col:col+8] = np.round(idct2(dct_block))
            bit_index += 1

        if bit_index >= len(binary):
            break


    img_array = np.clip(img_array, 0, 255)
    stego = img_array.astype(np.uint8)
    

    Image.fromarray(stego).save(output_image)
    print("Encoding complete.")


encode_dct("sample.png", "encoded.png", "ciaonefrate")   