import urllib.request
import collections
import re

# 1. 抓取网页
url = "http://www.pythonchallenge.com/pc/def/ocr.html"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'}) # 加个UA防止被拒
response = urllib.request.urlopen(req)
html = response.read().decode('utf-8')

# 2. 用 findall 抓取所有注释
matches = re.findall(r'<!--(.*?)-->', html, re.DOTALL)

# 3. 真正的乱码在最后一个注释里
garbage = matches[-1].strip()

# 4. 统计字符频率
counter = collections.Counter(garbage)

# 5. 按原文本顺序提取出出现次数少于 10 次的字母
answer = ""
for char in garbage:
    # 如果是字母，且出现次数极少（比如少于10次）
    if char.isalpha() and counter[char] < 10:
        answer += char
        
print("解密结果：", answer)