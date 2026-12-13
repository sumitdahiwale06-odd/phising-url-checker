from features import extract_features

result = extract_features("http://192.168.10.5/secure-login/verify.php?id=123")
for name, value in result.items():
    print(name, value)