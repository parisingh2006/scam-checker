# level 2: keyword list + simple risk count
scam_keywords = ["urgent","click here","otp","lottery","won","prize","blocked","verified","bank","claim"]

message = input("ENTER THE MESSAGE TO BE CHECKED : ").lower()

found_flags=[]  #as an empty basket

for i in scam_keywords:
    if i in message:
        found_flags.append(i)

flags_count=len(found_flags)

if flags_count==0:
     print("No obvious scam keywords found")
elif flags_count == 1:
    #f-string is formatted string
    print(f"⚠️ Suspicious: Found 1 red flag -> {found_flags}")
else:
  print(f"🚨 High Risk: Found {flags_count} red flags -> {found_flags}")