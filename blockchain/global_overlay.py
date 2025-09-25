class GlobalOverlay:
    def __init__(self):
        self.registered_domains = {}

    def register_domain(self, domain, smart_contract):
        self.registered_domains[domain] = smart_contract