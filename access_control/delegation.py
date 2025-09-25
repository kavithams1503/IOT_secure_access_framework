def delegate_access(source_contract, target_contract, pseudo_id, policy):
    if source_contract.verify_access(pseudo_id, policy):
        target_contract.assign_access(pseudo_id, policy)
        return True
    return False