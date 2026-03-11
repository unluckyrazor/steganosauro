
from scipy.fftpack import dctn, idctn


# dct 
def dct2(block):
    return dctn(block, norm='ortho')

def idct2(block):
    return idctn(block, norm='ortho')


# message conersion
def message_to_binary(message):
    
    return ''.join(format(ord(c), '08b') for c in message)

def file_to_binary(filepath):
    with open(filepath, 'rb') as f:  # read bytes
        data = f.read()
    return ''.join(format(byte, '08b') for byte in data)