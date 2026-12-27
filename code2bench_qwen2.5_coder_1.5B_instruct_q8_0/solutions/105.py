ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
hundreds = ["", "one hundred", "two hundred", "three hundred", "four hundred", "five hundred", "six hundred", "seven hundred", "eight hundred", "nine hundred"]

def _int_to_text(num: int) -> str:
    if num == 0:
        return "zero"
    
    result = ""
    for i in range(3, -1, -1):
        digit = (num // (10 ** i)) % 10
        if digit > 0:
            if i == 2:
                result += hundreds[digit]
            elif i == 1:
                result += tens[digit] + " "
            else:
                result += ones[digit] + " "
    return result.strip()