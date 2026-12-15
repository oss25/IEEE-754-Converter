def ieee(number):
    s = None
    e = None
    m = None
    bias = 127
    final_ieee = None

    # Determine the sign of the number
    if number < 0:
        s = '1'
    else:
        s = '0'

    if number == 0:
        return s + '0'* 8 + '0'* 23

    # Convert the number from decimal to binary
    abs_number = abs(number)
    int_part = int(abs_number)
    frac_part = abs_number - int_part

    bin_int = bin(int_part)[2:]

    bin_frac = ""
    temp_frac = frac_part
    for i in range(24):
        temp_frac *= 2
        bit = int(temp_frac)
        bin_frac += str(bit)
        temp_frac -= bit
        if temp_frac == 0:
            break


    binary_str = f"{bin_int}.{bin_frac}"

    # Normalize the resulting number
    if int_part > 0:
        E = len(bin_int) - 1
        combined_bits = bin_int[1:] + bin_frac
    else:
        first_one_index = bin_frac.find("1")
        E = -(first_one_index + 1)
        combined_bits = bin_frac[first_one_index + 1:]
    e_val = E + bias
    e = format(e_val , '08b')

    m = combined_bits[:23].ljust(23, '0')

    final_ieee = s + e + m
    return final_ieee


print(ieee(0))
print(ieee(-23.1))
print(ieee(5.75))
print(ieee(3.1))
print(ieee(-0.2))