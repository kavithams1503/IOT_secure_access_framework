def generate_pseudonymous_id(device_id):
    return f"pseudo_{hash(device_id)}"