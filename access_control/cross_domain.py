def cross_domain_request(global_overlay, source_domain, target_domain, pseudo_id, policy):
    source_contract = global_overlay.registered_domains.get(source_domain)
    target_contract = global_overlay.registered_domains.get(target_domain)

    if not source_contract or not target_contract:
        return False

    return delegate_access(source_contract, target_contract, pseudo_id, policy)