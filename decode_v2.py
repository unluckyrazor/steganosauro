import numpy as np
from PIL import Image
from scipy.fftpack import dct, idct
from dct_utils import dct2 

def decode_dct(stego_image):
    img = Image.open(stego_image).convert('RGB')
    img_array = np.array(img, dtype=float)

    h, w, _ = img_array.shape
    binary = ""
    for channel in range(3):
        for row in range(0, h, 8):
            for col in range(0, w, 8):

                block = img_array[row:row+8, col:col+8, channel]

                if block.shape != (8, 8):
                    continue

                dct_block = dct2(block)

                # Inside your loop:
                r, c = 4,4
                Q = 100
            
                coeff = dct_block[r, c]
                #if abs(coeff) < 10:
                  #  continue
                index = round(coeff / Q)
                bit = index % 2
    # Check if the coefficient is closer to an even or odd multiple of Q
            
                binary += str(bit)

        # Convert bits → characters
        message = ""
        for i in range(0, len(binary), 8):
            byte = binary[i:i+8]
            char = chr(int(byte, 2))
            if char == '\x00':
                break
            
            message += chr(int(byte, 2))
            print("decoded coeff:", coeff, "bit:", bit)
        print ("decoded")
        
        return message

print (decode_dct("encoded.png"))