strings = '1h 45m,360s,25m,30m 120s,2h 60s'
amount = []

strings = strings.replace(' ', ',')
strings = strings.split(',')

for string in strings:
   if 'm' in string:
       amount.append(int(string.replace('m', '')))
   if 'h' in string:
       amount.append(int(string.replace('h', '')) * 60)
   if 's' in string:
       amount.append(int(string.replace('s', '')) // 60)    

print(sum(amount))