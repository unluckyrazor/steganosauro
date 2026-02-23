import numpy as np
from PIL import Image
from scipy.fftpack import dct, idct


# ---------- Helper DCT functions ----------
def dct2(block):
    return dct(dct(block.T, norm='ortho').T, norm='ortho')

def idct2(block):
    return idct(idct(block.T, norm='ortho').T, norm='ortho')


# ---------- Message helpers ----------
def message_to_binary(message):
    
    return ''.join(format(ord(c), '08b') for c in message)

