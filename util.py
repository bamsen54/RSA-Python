
def divide_byte_array_into_sub_blocks( byte_array, key_size_bytes ):

    sub_blocks = []

    sub_block = bytearray( 0 )

    for byte in byte_array:

        if len( sub_block ) == key_size_bytes - 11:

            sub_blocks.append( sub_block )
            sub_block = bytearray( 0 )

        sub_block.append( byte )   

    if len( sub_block ) > 0:
        sub_blocks.append( sub_block )

    return sub_blocks  

def divide_hex_string_in_parts( hex_string, key_size_bytes ):

    hex_strings = []

    sub_hex_string = ''
    
    for h in hex_string:

        if len( sub_hex_string ) == ( 2 * key_size_bytes ):

            hex_strings.append( sub_hex_string ) 
            sub_hex_string = ''

        sub_hex_string += h

    if len( sub_hex_string ) > 0:
        hex_strings.append( sub_hex_string )

    return hex_strings 


    