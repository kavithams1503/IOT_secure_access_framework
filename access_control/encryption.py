def cp_abe_encrypt(data, policy):
    return f"encrypted({data}) with policy({policy})"

def cp_abe_decrypt(encrypted_data, attributes):
    return f"decrypted({encrypted_data}) with attributes({attributes})"