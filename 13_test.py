from datetime import datetime

# 13.1 Write the current date as a string to today.txt
now = datetime.now()
with open('today.txt', 'w', encoding='utf-8') as f:
    f.write(now.strftime('%Y-%m-%d %H:%M:%S'))
print('Wrote:', now)

# 13.2 Read the text file today.txt into the string today_string
with open('today.txt', 'r', encoding='utf-8') as f:
    today_string = f.read().strip()
print('Read today_string:', today_string)

# 13.3 Parse the date from today_string
parsed = datetime.strptime(today_string, '%Y-%m-%d %H:%M:%S')
print('Parsed datetime:', parsed)
