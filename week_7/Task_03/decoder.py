# This function takes in an input (code) that is one or more octal as a singular string and converts each octal into
# decimal and returns them as a singular string of one or more decimal numbers
def decode(code):
    inputs = code.split()
    outputs = []
    for octal in inputs:
        decimal = 0
        for x in range(len(octal)):
            digit = int(octal[x]) * 8 ** (len(octal)-(x+1))
            decimal += digit
        outputs.append(str(decimal))
    output = ' '.join(outputs)
# The .join method takes a list of strings (outputs) and joins each element in order of the list into a singular string
# separating each of them by the string defined immediately before the .join method and returns the singular string
# into 'output'
    return output
code = "36 690"
num = decode(code)
print(num)
