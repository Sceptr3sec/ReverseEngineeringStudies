import base64

data = "Hello World".encode("utf-8")

encoded_bytes = base64.b64encode(data)

encoded_string = encoded_bytes.decode("utf-8")
print(encoded_string)

encoded_bytes = encoded_string.encode("utf-8")
decoded_bytes = base64.b64decode(encoded_bytes)
decoded_string = decoded_bytes.decode("utf-8")
print(decoded_string)