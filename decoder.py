import base64, zlib
data = 'eJwljjsOwjAQBe_imiJeez_OZZC9fitoE1Ih7o4Rzbypnuad7nHgfKT9dVy4pftzpj1lAikoplcYgwkYzFvXCKqZdRgVVRGuwZmGt0LsY0Mf3UdrQ5f7ImcTixpSBexG6FltSraA_S7Xls07PMR5UhNllFxbWiHXieNfU9PnCwYrMFA'
decoded = base64.urlsafe_b64decode(data + "==")
print(zlib.decompress(decoded).decode())
