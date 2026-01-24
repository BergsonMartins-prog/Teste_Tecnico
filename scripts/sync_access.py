import json

ROLE_MAPPING = {
    "clickhouse-readonly@empresa.com": "readonly",
    "clickhouse-analytics@empresa.com": "analytics_rw",
    "clickhouse-admin@empresa.com": "admin",
}

# Mock ClickHouse client
class ClickHouseClient:
    def create_role(self, role):
        print(f"CRIAR ROLE SE NÃO EXISTENTE {role}")

    def grant_role(self, user, role):
        print(f"GARANTIR {role} PARA {user}")

    def revoke_all(self, user):
        print(f"REVOGAR TUDO {user}")

def load_groups(path):
    with open(path) as f:
        return json.load(f)["groups"]

def sync():
    ch = ClickHouseClient()
    groups = load_groups("sample_groups.json")

    desired_access = {}

    # Build desired state
    for group in groups:
        role = ROLE_MAPPING.get(group["email"])
        if not role:
            continue
        ch.create_role(role)
        for user in group["members"]:
            desired_access.setdefault(user, set()).add(role)

    for user, roles in desired_access.items():
        ch.revoke_all(user)
        for role in roles:
            ch.grant_role(user, role)

if __name__ == "__main__":
    sync()