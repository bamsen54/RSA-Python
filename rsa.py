from rsa_math import *
from util import *
import secrets

def create_block(byte_array, key_size_bytes):
    padding_length = key_size_bytes - 3 - len(byte_array)
    block = bytearray(key_size_bytes)

    block[0] = 0
    block[1] = 2

    for k in range(padding_length):
        block[2 + k] = secrets.randbelow( 254 ) + 1

    separator_index = 2 + padding_length
    block[separator_index] = 0
    block[separator_index + 1 : key_size_bytes] = byte_array

    return block

def get_message_from_block(block, key_size_bytes):
    message_start_index = -1
    for k in range(10, len(block)):
        if block[k] == 0:
            message_start_index = k + 1
            break

    if message_start_index == -1 or message_start_index >= key_size_bytes:
        return bytearray()

    return block[message_start_index : key_size_bytes]

def encrypt_block(block, e, n):
    block_as_int = int.from_bytes(block, 'big')
    cipher_as_int = mod_exp(block_as_int, e, n)
    return cipher_as_int

def encrypt(message, e, n, key_size_bytes):
    chipher_hex = ''
    hex_limit = key_size_bytes * 2 

    message_as_bytes_array = bytearray( message.encode('utf-8') )
    sub_blocks = divide_byte_array_into_sub_blocks( message_as_bytes_array, key_size_bytes - 11 ) 

    for sub_block in sub_blocks:
        full_block = create_block( sub_block, key_size_bytes )
        cipher_as_int = encrypt_block( full_block, e, n )
        
        formatted_block = f"{cipher_as_int:0{hex_limit}x}"
        
        if len(formatted_block) > hex_limit:
            formatted_block = formatted_block[-hex_limit:]
            
        chipher_hex += formatted_block

    return chipher_hex

def decrypt(hex_chipher, d, n, key_size_bytes):
    message_byte_array = bytearray()
    hex_blocks = divide_hex_string_in_parts( hex_chipher, key_size_bytes )

    for hex_block in hex_blocks:
        chiper_as_int = int( hex_block, 16 )
        plain_as_int = mod_exp( chiper_as_int, d, n )
        
        plain_as_bytes = plain_as_int.to_bytes( key_size_bytes, 'big' )
        
        message_part = get_message_from_block( plain_as_bytes, key_size_bytes )
        message_byte_array.extend(message_part)

    return message_byte_array.decode('utf-8')