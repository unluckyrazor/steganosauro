import numpy as np
from PIL import Image
from scipy.fftpack import dct, idct
from dct_utils import dct2 

def decode_dct(stego_image):
    img = Image.open(stego_image).convert('L')
    img_array = np.array(img, dtype=float)

    h, w = img_array.shape
    binary = ""

    for row in range(0, h, 8):
        for col in range(0, w, 8):

            block = img_array[row:row+8, col:col+8]

            if block.shape != (8, 8):
                continue

            dct_block = dct2(block)

            # Inside your loop:
            r, c = 1,2
            Q = 5
        
            coeff = dct_block[r, c]
            index = round(coeff / Q)
            bit = index % 2
# Check if the coefficient is closer to an even or odd multiple of Q
        
            binary += str(bit)

    # Convert bits → characters
    message = ""
    for i in range(0, len(binary), 8):
        if message.endswith('\x00'):
            return message[:-1]
        byte = binary[i:i+8]
        
        message += chr(int(byte, 2))
        print("decoded coeff:", coeff, "bit:", bit)
    print ("decoded")
    
    return message

print (decode_dct("encoded.png"))