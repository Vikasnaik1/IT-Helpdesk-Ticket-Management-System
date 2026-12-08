import re

CATEGORIES = [
    "Network & Connectivity",
    "Access & Identity",
    "Hardware & Peripherals",
    "Software & Applications",
    "Security & Compliance",
    "General IT",
]

PRIORITIES = ["Critical", "High", "Medium", "Low"]

STATUSES = ["Open", "In Progress", "Resolved", "Closed"]


def analyze_ticket(title, description):
    text = f"{title} {description}".lower()

    category_rules = {
        "Network & Connectivity": [
            "wifi",
            "wi-fi",
            "internet",
            "vpn",
            "network",
            "connection",
            "ethernet",
            "dns",
            "latency",
            "disconnect",
            "lan",
        ],
        "Access & Identity": [
            "password",
            "login",
            "locked",
            "account",
            "mfa",
            "2fa",
            "permission",
            "access",
            "sso",
            "reset",
            "credentials",
        ],
        "Hardware & Peripherals": [
            "laptop",
            "screen",
            "keyboard",
            "mouse",
            "battery",
            "monitor",
            "printer",
            "dock",
            "overheating",
            "power",
            "charger",
        ],
        "Software & Applications": [
            "install",
            "crash",
            "update",
            "excel",
            "outlook",
            "teams",
            "slack",
            "license",
            "bug",
            "error",
            "software",
            "application",
        ],
        "Security & Compliance": [
            "phishing",
            "virus",
            "malware",
            "suspicious",
            "breach",
            "hacked",
            "spam",
            "unauthorized",
            "security",
            "ransomware",
        ],
    }

    detected_category = "General IT"
    max_matches = 0
    for category, keywords in category_rules.items():
        matches = sum(1 for kw in keywords if re.search(rf"\b{re.escape(kw)}\b", text))
        if matches > max_matches:
            max_matches = matches
            detected_category = category

    critical_terms = [
        "outage",
        "server down",
        "breach",
        "hacked",
        "ransomware",
        "production down",
        "all users",
        "urgent",
        "system down",
    ]
    high_terms = [
        "cannot login",
        "locked out",
        "crash",
        "not working",
        "vpn",
        "deadline",
        "blocked",
        "blue screen",
        "unable to connect",
    ]
    low_terms = [
        "how to",
        "request",
        "new mouse",
        "question",
        "minor",
        "guide",
        "license",
        "inquiry",
    ]

    if any(term in text for term in critical_terms) or detected_category == "Security & Compliance":
        priority = "Critical"
    elif any(term in text for term in high_terms):
        priority = "High"
    elif any(term in text for term in low_terms):
        priority = "Low"
    else:
        priority = "Medium"

    suggestions = {
        "Network & Connectivity": (
            "1. Toggle Wi-Fi off and on, or verify Ethernet cable connection.\n"
            "2. Restart the corporate VPN client and test external internet reachability.\n"
            "3. Flush local DNS resolver cache (ipconfig /flushdns) if internal hosts fail."
        ),
        "Access & Identity": (
            "1. Attempt credential recovery via the self-service SSO reset portal.\n"
            "2. Verify workstation date/time sync is set to automatic for MFA codes.\n"
            "3. Clear browser cookies or test authentication in an incognito session."
        ),
        "Hardware & Peripherals": (
            "1. Disconnect docking stations/peripherals and perform a full power cycle.\n"
            "2. Inspect AC adapter seating, battery indicator LEDs, and display cables.\n"
            "3. Record the hardware asset tag ID for expedited bench replacement."
        ),
        "Software & Applications": (
            "1. Terminate hung processes via Task Manager and relaunch the application.\n"
            "2. Check Software Center / OS Settings for pending security or app patches.\n"
            "3. Confirm active seat license assignment under your directory profile."
        ),
        "Security & Compliance": (
            "1. Isolate the workstation from Wi-Fi and wired networks immediately.\n"
            "2. Do not interact with suspicious attachments, links, or prompts.\n"
            "3. Escalated automatically to Security Operations for incident containment."
        ),
        "General IT": (
            "1. Reboot the workstation to clear transient memory and service locks.\n"
            "2. Capture a full-screen screenshot of any error dialog or status code.\n"
            "3. A support engineer has been queued to review your request."
        ),
    }

    return {
        "category": detected_category,
        "priority": priority,
        "ai_suggestion": suggestions[detected_category],
    }
