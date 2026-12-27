import re

def fix_fracs(string: str) -> str:
    # Regular expression to match LaTeX fractions
    fraction_pattern = r'\\frac{([^}]+)}{([^}]+)}'
    
    # Function to correct the fraction if it's not properly formatted
    def correct_fraction(match):
        numerator, denominator = match.groups()
        return f'{{ {numerator} }}/{{ {denominator} }}'
    
    # Replace all occurrences of LaTeX fractions with correctly formatted ones
    corrected_string = re.sub(fraction_pattern, correct_fraction, string)
    
    return corrected_string