def generate_platform_hash(device_id):
    return hash(device_id + "TPM")