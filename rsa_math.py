

def mod_exp( base, exponent, mod ):

    result = 1

    binary_form = format( exponent, 'b' )

    for bit in binary_form:

        result = result ** 2 % mod

        if bit == '1' :
            result = result * base % mod
          
    return result   