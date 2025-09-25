# IoT–Blockchain Access Framework with Bi-GCN

This repository implements a secure access control framework for IoT–Cloud integration using blockchain, TPM-based identity binding, and Bi-GCN anomaly detection.

```
iot-blockchain-access-framework/
├── blockchain/
│   ├── local_chain.py
│   ├── global_overlay.py
│   └── smart_contracts.py
├── identity/
│   ├── tpm.py
│   ├── pseudonym.py
│   └── attribute_authority.py
├── access_control/
│   ├── encryption.py
│   ├── delegation.py
│   └── cross_domain.py
├── anomaly_detection/
│   ├── bigcn_model.py
│   ├── trust_manager.py
│   └── policy_adjustment.py
├── validation/
│   └── gan_validator.py
├── main.py
├── README.md
├── requirements.txt
```
## Modules

- `blockchain/`: Local and global blockchain logic
- `identity/`: TPM hash generation and pseudonymous ID creation
- `access_control/`: CP-ABE encryption, delegation, and cross-domain access
- `anomaly_detection/`: Bi-GCN scoring and adaptive policy adjustment
- `validation/`: GAN-based block validation

## Usage

```bash
pip install -r requirements.txt
python main.py
