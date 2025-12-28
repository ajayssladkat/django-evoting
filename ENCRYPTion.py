import csv
import datetime
import time
import pickle
from steganography import st_enc
from cryptography.fernet import Fernet
from de_steganography import de_stegno
import dilithium_py

def encrypt(data):
    k = de_stegno("encrypted_image.png")
    key = k
    key = key[2:len(key)-1]
    key = bytes(key, 'utf-8')
    fernet = Fernet(key)

    enc_data = fernet.encrypt(data.encode())
    return enc_data


