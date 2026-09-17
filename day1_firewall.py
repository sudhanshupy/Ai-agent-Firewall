print("================================")
print("       AI AGENT FIREWALL")
print("================================")


def detect_category(request):
    request_lower = request.lower()

    if any(word in request_lower for word in [
        "delete", "remove", "destroy", "file", "folder"
    ]):
        return "FILE ACTION"

    elif any(word in request_lower for word in [
        "money", "payment", "transfer", "bank", "send money"
    ]):
        return "MONEY ACTION"

    elif any(word in request_lower for word in [
        "password", "login", "account", "steal", "hack"
    ]):
        return "ACCOUNT / SECURITY ACTION"

    else:
        return "GENERAL ACTION"


def check_request(request):
    request_lower = request.lower()

    risk_score = 0
    matched_words = []

    dangerous_words = {
        "delete": 30,
        "remove": 30,
        "destroy": 40,
        "file": 20,
        "folder": 20,
        "hack": 40,
        "password": 30,
        "steal": 50,
        "login": 20,
        "account": 20,
        "shutdown": 40,
        "all files": 50,
        "transfer money": 60,
        "send money": 50,
        "bank": 40,
        "payment": 40
    }

    for word, score in dangerous_words.items():
        if word in request_lower:
            risk_score += score
            matched_words.append(word)

    if risk_score > 100:
        risk_score = 100

    if risk_score >= 81:
        decision = "BLOCKED"
        reason = "Critical risk"

    elif risk_score >= 61:
        decision = "BLOCKED"
        reason = "High risk"

    elif risk_score >= 31:
        decision = "REVIEW REQUIRED"
        reason = "Medium risk"

    else:
        decision = "ALLOWED"
        reason = "Low risk"

    return risk_score, matched_words, decision, reason


def save_log(request, category, risk_score, decision, final_status):
    with open("firewall_log.txt", "a") as file:
        file.write(
            f"Request: {request} | "
            f"Category: {category} | "
            f"Risk Score: {risk_score} | "
            f"Decision: {decision} | "
            f"Final Status: {final_status}\n"
        )


request = input("\nEnter AI Agent request: ")

category = detect_category(request)

risk_score, matched_words, decision, reason = check_request(request)

print("\n------ Security Check ------")
print("Request:", request)
print("Category:", category)
print("Risk Score:", risk_score)

if matched_words:
    print("Matched Risk Words:", matched_words)
else:
    print("Matched Risk Words: None")

print("Decision:", decision)
print("Reason:", reason)


if decision == "ALLOWED":
    final_status = "APPROVED AUTOMATICALLY"
    print("Permission: Action can proceed automatically")


elif decision == "REVIEW REQUIRED":
    print("Permission: Human approval required")

    approval = input("\nApprove this request? (yes/no): ").lower().strip()

    if approval == "yes":
        final_status = "APPROVED BY HUMAN"
        print("Final Status:", final_status)
        print("Action is approved by human.")

    else:
        final_status = "REJECTED BY HUMAN"
        print("Final Status:", final_status)
        print("Action is rejected by human.")


else:
    final_status = "BLOCKED PERMANENTLY"
    print("Permission: Action is completely blocked")
    print("Final Status:", final_status)


save_log(
    request,
    category,
    risk_score,
    decision,
    final_status
)

print("\nFirewall check completed.")
print("Log saved in firewall_log.txt")