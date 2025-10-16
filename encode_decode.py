import base64, binascii

SAMPLE = "this is simple encoding technique in malware analysis."

def encodes(s: str):
	b = s.encode()
	return base64.b64encode(b).decode(), binascii.hexlify(b).decode()
	
def decodes(b64: str, hx: str):
	return base64.b64decode(b64).decode(), binascii.unhexlify(hx).decode()
	
def main():
	b64, hx = encodes(SAMPLE)
	print("base64 encoded:", b64[:80])
	print("hex encoded :", hx[:80])
	
	dec_b64, dec_hex = decodes(b64, hx)
	print("\n Base64 decoded:", dec_b64)
	print("Hex decoded:", dec_hex)
	
if __name__ == "__main__":
	main()