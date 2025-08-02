import random
import cv2
import numpy as np
import pywt
from reedsolo import RSCodec

rsc = RSCodec(4)
block_step = 4
q = 30

def encode_num(num: int):
    data = num.to_bytes(4, byteorder='big')
    encoded_data = rsc.encode(data)
    return ''.join(f'{byte:08b}' for byte in encoded_data)

def embed_block(block, bit):
    U, S, V = np.linalg.svd(block)
    S[0] = (S[0] // q + 0.25 + 0.5 * int(bit)) * q
    return np.dot(U, np.dot(np.diag(S), V))

def extract_block(block) -> int:
    U, S, V = np.linalg.svd(block)
    return int(S[0] % q > q/2)

def embed(input_path: str, output_path: str, num: int):
    bits = encode_num(num)
    img = cv2.imread(input_path, flags=-1)
    yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    y = yuv[:, :, 0].astype(np.float32)
    coffes = pywt.wavedec2(y, 'haar', level=1)
    cA, (cH, cV, cD) = coffes
    height, width = cA.shape

    for i in range(0, height, block_step):
        for j in range(0, width, block_step):
            block = cA[i:i+block_step, j:j+block_step]
            bit = bits[int(i / block_step % 64)]
            cA[i:i+block_step, j:j+block_step] = embed_block(block, bit)

    yuv[:, :, 0] = pywt.waverec2(coffes, 'haar')
    img = cv2.cvtColor(yuv, cv2.COLOR_YCrCb2BGR)
    cv2.imwrite(output_path, img)

def extract(input_path: str):
    img = cv2.imread(input_path, flags=-1)
    yuv = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)
    y = yuv[:, :, 0].astype(np.float32)
    coffes = pywt.wavedec2(y, 'haar', level=1)
    cA, (cH, cV, cD) = coffes
    height, width = cA.shape

    bits = np.zeros((height // block_step, width // block_step))
    for i in range(0, height, block_step):
        for j in range(0, width, block_step):
            block = cA[i:i+block_step, j:j+block_step]
            bits[i // block_step, j // block_step] = extract_block(block)
    bits = np.mean(bits, axis=1)[:64]
    data = np.packbits(bits > 0.5).tobytes()

    try:
        decoded_data = rsc.decode(data)
        return int.from_bytes(decoded_data[0], byteorder='big')
    except:
        return None