import numpy as np
from PIL import Image
from dct_utils import dct2

MAGIC_NUMBER = "0101010001000110" 

def decode_dct(stego_image, output_file_base):
    #  apre e converte in ycbcr 
    try:
        img = Image.open(stego_image).convert('YCbCr')
    except Exception as e:
        return False, f"Cannot open image: {e}"
    y_channel, _, _ = img.split() #raccolgo il canale luminanza
    img_array = np.array(y_channel, dtype=float)
    
    
    h, w = img_array.shape
    binary_bits = "" #vettore dei bit che estrarro
    
    # Parametri che devono coincidere con l'encoder
    Q = 50 
    r, c = 4, 4

    # estrazione dei bit dal canale Y
    for row in range(0, h, 8):
        for col in range(0, w, 8):
            block = img_array[row:row+8, col:col+8]
            if block.shape != (8, 8):
                continue

            dct_block = dct2(block)
            coeff = dct_block[r, c]
            
            # troviamo il valore in base al numero di q piu vicino
            # se il resto della divisione è nella meta superiore di Q, è un '1'
            if (coeff % Q) > (Q / 2):
                binary_bits += "1"
            else:
                binary_bits += "0"

    # parsing
    # prende extension fino a null terminator 
    ext = ""
    index = 0 #indice che mi scorre i bit del file bin

    extracted_magic = binary_bits[:16]
    if extracted_magic != MAGIC_NUMBER:
        return False, "ERROR - no steno message found (magic number mismatch)"
    index += 16

    try:
        while True:
            current_byte = binary_bits[index:index+8] 
            
            char_code = int(current_byte, 2)
            index += 8
            if char_code == 0: # Null terminator
                break
            ext += chr(char_code)
            if len(ext) > 10:
                return False, "Corrupted data: extension too long"
        
        # estrazione length
        
        
        length=(int(binary_bits[index:index+32], 2))
        index += 32

        # file content
        file_binary = binary_bits[index : index + length]
        file_bytes_list = []
        for j in range(0, len(file_binary), 8):
            file_bytes_list.append(int(file_binary[j:j+8], 2))
        file_bytes = bytes(file_bytes_list) 

        # saving
        output_path = output_file_base + ext
        try:
            with open(output_path, 'wb') as f:
                f.write(file_bytes)
        except Exception as e:
            return False, f"Cannot save output file: {e}"

        return True, 'Decoded successfully!'
    
    except Exception as e:
        return False, f"Decoding failed: {e}"
