import numpy as np
from PIL import Image

from dct_utils import dct2, idct2, message_to_binary, file_to_binary
import os



def test_resilience(encoded_png, output_jpeg, quality=75):
    img = Image.open(encoded_png).convert('RGB')
    img.save(output_jpeg, format='JPEG', quality=quality)
    

# encoding
def encode_dct(input_image, output_image, secret_file):
    
    ext = os.path.splitext(secret_file)[1]  # prende l'estensione del file 
    ext_binary = message_to_binary(ext) + '00000000'  # mette il nullterm
    file_binary = file_to_binary(secret_file) #converte in bianrio
    length = len(file_binary)
    length_binary = format(length, '032b') * 3  # 96 bits total  # lunghezza in binario fixd len di 32 bit con padding 0 3 volte per ridondanza
    binary = ext_binary + length_binary + file_binary #file completo da nascondere
    
    
    
    img = Image.open(input_image).convert('RGB') 
    img_array = np.array(img, dtype=float)

    bit_index = 0

    h, w, _ = img_array.shape 
    
    available_bits = (h // 8) * (w // 8) * 3        
    if len(binary) > available_bits:
        print("ERROR: file too large to embed in this image!")
        return
    
    
    
    #ciclando tra i blocchi 
    for channel in range(3):
        for row in range(0, h, 8):
            for col in range(0, w, 8):

                if bit_index >= len(binary):
                    break

                block = img_array[row:row+8, col:col+8, channel]

                if block.shape != (8, 8):
                    continue

                dct_block = dct2(block) #faccio dct 

                r, c = 0, 1
                Q = 150  # fattore di quantizzazione
                bit = int(binary[bit_index])

                coeff = dct_block[r, c]
                quantized_coeff = round(coeff / Q) * Q
            

                if bit == 0:    # se il bit che voglio embeddare e' zero e il piu vicino multiplo di q e' dispari gli aggiungo un q per farlo diventare pari
                    if int(quantized_coeff / Q) % 2 != 0:
                        quantized_coeff += Q
                else:
                    if int(quantized_coeff / Q) % 2 == 0: #come sopra al contrario
                            quantized_coeff += Q

                dct_block[r, c] = quantized_coeff
                print("bit:", bit, "after:", dct_block[r, c])
                img_array[row:row+8, col:col+8,channel] = np.round(idct2(dct_block)) #inverse dct e lo metto nell'immagine modificata 
                bit_index += 1 

            if bit_index >= len(binary):
                break


    img_array = np.clip(img_array, 0, 255)
    
    
    

    Image.fromarray(img_array.astype(np.uint8), mode='RGB').save(output_image, format='PNG')
    print("Encoding complete.")
    
    
    
    
 
# fare GUI 
#tutto tradeoff tra qualita / capacita / resilienza/ percepibilita/ accuratezza  '
# maye fix for values near to zero 


encode_dct("sample.png", "encoded.png", "prova.txt")
test_resilience("encoded.png", "encoded.jpg", quality=100)   