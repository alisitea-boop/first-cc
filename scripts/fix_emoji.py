import sys
filepath = r"D:\first cc\generate_spotify_ui.py"
with open(filepath, "rb") as f:
    content = f.read()

# Replace the emoji line
old = b'    print(f"\\n\xe2\x9c\x85 \xe7\x94\x9f\xe6\x88\x90\xe5\xae\x8c\xe6\x88\x90\xef\xbc\x81\xe5\x85\xb1 12 \xe4\xb8\xaa\xe6\x96\x87\xe4\xbb\xb6")\n'
new = b'    print(f"\\n[完成] 生成完毕! 共 12 个文件")\n'
content = content.replace(old, new, 1)

with open(filepath, "wb") as f:
    f.write(content)

print("Fixed!")
