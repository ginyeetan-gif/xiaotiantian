file_path = r'c:\Users\ginye\OneDrive\Desktop\小天天的网页\index.html'

with open(file_path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 找到需要替换的行（第122行，索引是121）
for i, line in enumerate(lines):
    if '这里是小天天在互联网上的' in line:
        lines[i] = '          这里是小天天的个人网站，小天天是一名资深的照骗创作家，在2026年2月4日拥有7天的丰富抖音直播经验。\n'
        break

with open(file_path, 'w', encoding='utf-8') as f:
    f.writelines(lines)

print("替换完成！")
