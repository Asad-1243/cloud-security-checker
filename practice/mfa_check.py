import json

with open("practice/users.json", "r") as f:
    data = json.load(f)


def check_mfa(users):
    finding = []
    for i in users:
        if i.get("mfa_enabled") is None:
            x = {
                "name": i.get("name"),
                "issue": f"User {i.get("name")} does not have an MFA at all.",
            }
            finding.append(x)

        elif i.get("mfa_enabled") == False:
            if i.get("is_admin") == False:
                x = {
                    "name": i.get("name"),
                    "issue": f"User {i.get("name")} does not have an MFA enabled.",
                    "severity": "Medium",
                }
                finding.append(x)
            else:
                x = {
                    "name": i.get("name"),
                    "issue": f"User {i.get("name")} does not have an MFA enabled and is an admin.",
                    "severity": "High",
                }
                finding.append(x)
    return finding


with open("practice/findings.json", "w") as f:
    json.dump(check_mfa(data), f, indent=10)
x = check_mfa(data)

for i in x:
    print(i)
