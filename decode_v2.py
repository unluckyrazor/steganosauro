import numpy as np
from PIL import Image
from collections import Counter
from dct_utils import dct2 


def decode_dct(stego_image, output_file):
    
    img = Image.open(stego_image).convert('RGB')
    img_array = np.array(img, dtype=float) #apro e mi prendo i valori 

    h, w, _ = img_array.shape
    binary = "" #
    for channel in range(3):
        for row in range(0, h, 8):
            for col in range(0, w, 8):

                block = img_array[row:row+8, col:col+8, channel]

                if block.shape != (8, 8):
                    continue   

                dct_block = dct2(block)
                
                r, c = 1,1
                Q = 200
            
                coeff = dct_block[r, c]
                
                index = round(coeff / Q)
                bit = index % 2
    # vedo se il coerf e' piu vicino a un pari o dispari multiplo di Q
            
                binary += str(bit)

            
    # read  until null /  fino a null c'e l'extensjion / controllo di byte in byte 
    ext = ""
    i = 0
    while True:
        byte = binary[i:i+8]
        char = chr(int(byte, 2))
        i += 8
        if char == '\x00':
            break
        ext += char
    
    # leggi lunghezza che ho codificato in encoding / 32 bit 
    len1 = int(binary[i:i+32], 2)
    len2 = int(binary[i+32:i+64], 2)
    len3 = int(binary[i+64:i+96], 2)
    i += 96
    
    length = Counter([len1, len2, len3]).most_common(1)[0][0]
    print(f"length votes: {len1}, {len2}, {len3}") #votazione per maggioranza   

    # il resto sono i bits veri del file li metto in una lista (sono stringhe in bin)
    file_binary = binary[i:i+length]
    
    # convert bits back to bytes / 
    file_bytes_list = []
    for j in range(0, length, 8):
        byte = file_binary[j:j+8]        # take 8 bits
        file_bytes_list.append(int(byte, 2))  
    file_bytes = bytes(file_bytes_list) #write prende bytes 
     
    with open(output_file + ext, 'wb') as f:  # write bites 
        f.write(file_bytes)            
    
    
    #print("decoded coeff:", coeff, "bit:", bit)
    print ("decoded")


decode_dct("encoded.jpg", "out")