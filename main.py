from blockchain.local_chain import LocalBlockchain
from blockchain.global_overlay import GlobalOverlay
from blockchain.smart_contracts import SmartContract

from identity.tpm import generate_platform_hash
from identity.pseudonym import generate_pseudonymous_id
from identity.attribute_authority import AttributeAuthority

from access_control.encryption import cp_abe_encrypt, cp_abe_decrypt
from access_control.cross_domain import cross_domain_request

from anomaly_detection.bigcn_model import bigcn
from validation.gan_validator import validate_block

from anomaly_detection.trust_manager import TrustManager
from anomaly_detection.policy_adjustment import adjust_policy

# Initialize blockchain domains
home_chain = LocalBlockchain("Home")
hospital_chain = LocalBlockchain("Hospital")

# Initialize smart contracts
home_contract = SmartContract("Home")
hospital_contract = SmartContract("Hospital")

# Register domains in global overlay
overlay = GlobalOverlay()
overlay.register_domain("Home", home_contract)
overlay.register_domain("Hospital", hospital_contract)

# Device identity setup
device_id = "Device123"
tpm_hash = generate_platform_hash(device_id)
pseudo_id = generate_pseudonymous_id(device_id)

print(f"[+] TPM Hash for {device_id}: {tpm_hash}")
print(f"[+] Pseudonymous ID: {pseudo_id}")

# Register device in home domain
home_contract.register_device(pseudo_id, tpm_hash)

# Attribute Authority issues attributes
aa = AttributeAuthority()
aa.issue_attributes("user123", ["Doctor", "Cardiologist"])

# Assign access policy
policy = {"role": "Doctor"}
home_contract.assign_access(pseudo_id, policy)

# Encrypt data using CP-ABE
data = "HeartRate: 92 bpm"
encrypted_data = cp_abe_encrypt(data, policy)
print(f"[+] Encrypted Data: {encrypted_data}")

# Anomaly detection using Bi-GCN
features = [0.8, 0.6, 0.9, 0.7]
anomaly_score = bigcn(features)
print(f"[+] Anomaly Score from Bi-GCN: {anomaly_score}")

# Trust and policy adjustment
tm = TrustManager()
tm.update_score(device_id, anomaly_score)
trust_score = tm.get_score(device_id)
print(f"[+] Trust Score for {device_id}: {trust_score}")

# Adjust policy based on trust
new_policy = adjust_policy(policy, trust_score)
print(f"[+] Adjusted Access Policy: {new_policy}")

# Validate block before appending
block = {"id": 101, "data": encrypted_data}
if validate_block(block):
    home_chain.append


