def _int_to_text(num: int) -> str:
    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    thousands = ["", "thousand", "million", "billion"]

    def helper(n: int) -> str:
        if n == 0:
            return ""
        elif n < 20:
            return ones[n] + " "
        elif n < 100:
            return tens[n // 10] + " " + helper(n % 10)
        else:
            return ones[n // 100] + " hundred " + helper(n % 100)

    if num == 0:
        return "zero"
    
    result = ""
    i = 0
    while num > 0:
        chunk = num % 1000
        if chunk != 0:
            result = helper(chunk) + thousands[i] + ", " + result
        num //= 1000
        i += 1
    
    return result.strip(", ")