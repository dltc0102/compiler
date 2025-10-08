import datetime
from datetime import timedelta
from typing import List, Tuple, Dict, Optional

def main():
    current_dt: datetime.datetime = datetime.datetime.now()

    in_three_days: datetime.datetime = current_dt + timedelta(days=3)
    in_three_hours: datetime.datetime = current_dt + timedelta(hours=3)

    curr_str: str = current_dt.strftime("%m/%d/%y %H:%M:%S")
    three_days_str: str = in_three_days.strftime("%m/%d/%y %H:%M:%S")
    three_hours_str: str = in_three_hours.strftime("%m/%d/%y %H:%M:%S")

    items: List = [curr_str, three_days_str, three_hours_str]
    for item in items:
        print(item)


if __name__ == "__main__":
    main()