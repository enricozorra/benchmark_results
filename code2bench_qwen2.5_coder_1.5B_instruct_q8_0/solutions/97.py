from typing import Union

def parse_interval(interval: Union[int, str]) -> int:
    if isinstance(interval, int):
        return interval
    elif isinstance(interval, str):
        try:
            number = int(interval[:-1])
            unit = interval[-1]
            if unit == 's':
                return number
            elif unit == 'h':
                return number * 3600
            elif unit == 'm':
                return number * 60
            elif unit == 'd':
                return number * 24 * 3600
            else:
                raise ValueError("Unsupported unit")
        except ValueError as e:
            raise ValueError(f"Invalid interval string: {e}")
    else:
        raise TypeError("Interval must be an integer or a string")