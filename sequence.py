def validate_dna(seq: str) -> str:
    seq = seq.strip().upper()
    for base in seq:
        if base not in 'ACTG':
            raise ValueError(f"invalid base: {base}")
    return seq

def melting_temperature(seq:str) -> int:
    seq = validate_dna(seq)
    count_a = seq.count('A')
    count_t = seq.count('T')
    count_c = seq.count('C')
    count_g = seq.count('G')

    return (2 * (count_a + count_t)) + (4 * (count_c + count_g))

if __name__ == "__main__":
    seq = input("enter the sequence:")
    print (f"melting temperature of {seq} is {melting_temperature(seq)} °C")