class SmartContract:
    def __init__(self, domain_name):
        self.domain = domain_name
        self.contract_data = {}

    def register_device(self, pseudo_id, tpm_hash):
        self.contract_data[pseudo_id] = {
            "tpm_hash": tpm_hash,
            "access_rights": []
        }

    def assign_access(self, pseudo_id, policy):
        if pseudo_id in self.contract_data:
            self.contract_data[pseudo_id]["access_rights"].append(policy)

    def verify_access(self, pseudo_id, requested_policy):
        return requested_policy in self.contract_data.get(pseudo_id, {}).get("access_rights", [])