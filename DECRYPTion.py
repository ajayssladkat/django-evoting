import csv
import datetime
import time
import pickle
from de_steganography import de_stegno
from cryptography.fernet import Fernet
import warnings 
import dilithium_py
warnings.filterwarnings('ignore')

def decrypt(data):
    k = de_stegno("encrypted_image.png")
    key = k
    key = key[2:len(key)-1]
    key = bytes(key, 'utf-8')
    fernet = Fernet(key)

    enc_data = data

    try:
        encMessage = enc_data
        encMessage = encMessage[2:len(encMessage)-1]
        encMessage = bytes(encMessage, 'utf-8')
        decMessage = fernet.decrypt(encMessage).decode()
    except:
        decMessage = -1
        
    return decMessage


# k = decrypt("b'gAAAAABm4Ic7Ge479pJ9bmXnnJhU42h7SqSxEvCtK-oaA-PMviouFWLDrnQMjC7yowmZwKKV6sgFivKKZs9zI0XJTqL09cka3Q=='")
# print(k)

