class AttributeAuthority:
    def __init__(self):
        self.user_attributes = {}

    def issue_attributes(self, user_id, attributes):
        self.user_attributes[user_id] = attributes

    def get_attributes(self, user_id):
        return self.user_attributes.get(user_id, [])

    def verify_policy(self, user_id, policy):
        user_attrs = set(self.get_attributes(user_id))
        required_attrs = set(policy.values())
        return required_attrs.issubset(user_attrs)