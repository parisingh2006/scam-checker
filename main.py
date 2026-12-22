# Level 3: Keyword list + Link & Pattern Checks

scam_keywords = [
    "urgent",
    "click here",
    "otp",
    "lottery",
    "won",
    "prize",
    "blocked",
    "verify",
    "bank",
    "claim",
    "kyc",
    "suspend",
    "upi",
    "refund",
]

suspicious_link_patterns = [
    "http://",
    "https://",
    "bit.ly",
    "tinyurl",
    ".xyz",
    ".top",
    "t.me/",
    "wa.me/",
]

message = input("Paste the message to check: ").lower()

found_flags = []

# 1. Check scam keywords
for word in scam_keywords:
  if word in message:
    found_flags.append(word)

# 2. Check suspicious links / shorteners
for pattern in suspicious_link_patterns:
  if pattern in message:
    found_flags.append(f"link:{pattern}")

# 3. Check for ALL CAPS shouting (common urgency trick)
raw_check = message  # kept simple; we can add raw text check in Level 4
flag_count = len(found_flags)

if flag_count == 0:
  print("✅ Safe: No obvious scam keywords or suspicious links found.")
elif flag_count == 1:
  print(f"⚠️ Suspicious: Found 1 red flag -> {found_flags}")
else:
  print(f"🚨 High Risk: Found {flag_count} red flags -> {found_flags}")