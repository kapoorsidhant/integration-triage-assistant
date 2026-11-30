error_codes = ["HTTP_503", "TIMEOUT", "AUTH"]

print(error_codes[0])      # first item: HTTP_503
print(error_codes[-1])     # last item: AUTH
print(len(error_codes))    # 3

error_codes.append("VALIDATION")

for code in error_codes:
    print("Seen error:", code)

print("Done looping")