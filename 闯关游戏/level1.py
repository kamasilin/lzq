# 第一关原始密文
ciphertext = "map"

# 构建解密表：密文向后移 2 位就是明文
# 所以 a 变成 c，b 变成 d，c 变成 e... y 变成 a，z 变成 b
intab = "abcdefghijklmnopqrstuvwxyz"
outtab = "cdefghijklmnopqrstuvwxyzab"  # <--- 这里修正了，这才是正确的方向

trantab = str.maketrans(intab, outtab)
plaintext = ciphertext.translate(trantab)

print(plaintext)