import numpy as np
from PIL import Image
import os

from dct_utils import dct2, idct2, message_to_binary, file_to_binary

MAGIC_NUMBER = "0101010001000110" 


# encoding
def encode_dct(input_image, output_image, secret_file):
    
    if os.path.getsize(secret_file) == 0:
        return False, "Secret file is empty"
    ext = os.path.splitext(secret_file)[1]  #prende ext
    ext_binary = message_to_binary(ext) + '00000000'  
    file_binary = file_to_binary(secret_file) 
    length = len(file_binary)
    length_binary = format(length, '032b')
    binary_message = MAGIC_NUMBER + ext_binary + length_binary + file_binary 
    
    # convert to ycbcr and split 
    try:
        img = Image.open(input_image).convert('YCbCr') 
        y_channel, cb_channel, cr_channel = img.split()
    except Exception as e:
        print(f"Error opening image: {e}")
        return False, 'Cannot open image'
    # modifichiamo y luminance 
    img_array = np.array(y_channel, dtype=float)

    bit_index = 0 #indice per il messaggio da nascondere
    h, w = img_array.shape 
    
    # Capacity checl
    available_bits = (h // 8) * (w // 8)      
    if len(binary_message) > available_bits:
        print(f"File is too large! Needs {len(binary_message)} bits, but only {available_bits} available.")
        return False, 'File is too large for the cover image'

    
    # iteriamo i blocchi 8x8
    for row in range(0, h, 8):
        for col in range(0, w, 8):
            if bit_index >= len(binary_message):
                break

            block = img_array[row:row+8, col:col+8]

            if block.shape != (8, 8):
                continue

            dct_block = dct2(block) 

            # par sulle freq medie 
            r, c = 4, 4  
            Q = 50 

            bit = int(binary_message[bit_index]) 
            val = dct_block[r, c]

            # metti il valore un po piu vicino a un certo valore di q in base al bit da nascondere 
            if bit == 1:
                dct_block[r, c] = np.floor(val / Q) * Q + (Q * 0.75)
            else:
                dct_block[r, c] = np.floor(val / Q) * Q + (Q * 0.25)

            # inverse dct e scrivo sul blocco 
            img_array[row:row+8, col:col+8] = np.round(idct2(dct_block)) 
            bit_index += 1 

        if bit_index >= len(binary_message):
            break

    # clippo e metto i valori modificati nella y
    img_array = np.clip(img_array, 0, 255)
    modified_y = Image.fromarray(img_array.astype(np.uint8), mode='L')
    
    # merge con gli altri canalin non modificati  e salvo in jpg
    final_img = Image.merge('YCbCr', (modified_y, cb_channel, cr_channel)).convert('RGB')
    
    try:
        final_img.save(output_image, format='JPEG', quality=95)
        return True, "Encoding complete"
    except Exception as e:
        return False, f"Cannot save output: {e}"

# test
#encode_dct("sample.png", "encoded.png", "prova.txt")
