words = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'eleven',
         'twelve', 'thirteen', 'fourteen', 'fifteen', 'sixteen', 'seventeen', 'eighteen', 'nineteen']

decades = ['twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy', 'eighty', 'ninety']

for d in decades:
    words.append(d)
    for i in range(9):
        words.append(str(d + words[i]))

for j in range(9):
    words.append(str(words[j] + 'hundred'))
    for k in range(99):
        words.append(str(words[j] + 'hundredand' + words[k]))

words.append('onethousand')
c = 0
for w in words:
    c += len(w)

print(c)