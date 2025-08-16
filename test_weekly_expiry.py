#!/usr/bin/env python3
"""
Test script to demonstrate the weekly expiry functionality
"""

from datetime import datetime, timedelta

def calculate_next_thursday_expiry():
    """
    Calculate next Thursday expiry date and format as {YY}{M}{dd}
    Returns: str - formatted expiry date (e.g., '25JUN15')
    """
    current_date = datetime.now()
    
    # Find next Thursday (weekly expiry is usually on Thursday)
    days_until_thursday = (3 - current_date.weekday()) % 7
    if days_until_thursday == 0:  # If today is Thursday
        days_until_thursday = 7  # Move to next Thursday
    
    # Calculate expiry date
    expiry_date = current_date + timedelta(days=days_until_thursday)
    
    # Format as {YY}{M}{dd} (e.g., 25JUN15 for June 15, 2025)
    expiry_formatted = expiry_date.strftime('%y%b%d').upper()
    
    return expiry_formatted

def test_weekly_expiry():
    """Test the weekly expiry functionality"""
    
    print("=== Testing Weekly Expiry Code ===\n")
    
    # Test 1: Parse date from CSV format "29-05-2025"
    print("Test 1: Parsing CSV date format")
    csv_date = "29-05-2025"
    try:
        expiry_date = datetime.strptime(csv_date, "%d-%m-%Y")
        expiry_formatted = expiry_date.strftime('%y%b%d').upper()
        print(f"CSV Date: {csv_date}")
        print(f"Parsed Date: {expiry_date}")
        print(f"Formatted: {expiry_formatted}")
        print(f"Fyers Symbol: NSE:NIFTY{expiry_formatted}18000CE")
        print()
    except ValueError as e:
        print(f"Error parsing date: {e}")
    
    # Test 2: Calculate next Thursday
    print("Test 2: Calculating next Thursday")
    next_thursday = calculate_next_thursday_expiry()
    print(f"Next Thursday Expiry: {next_thursday}")
    print(f"Fyers Symbol: NSE:NIFTY{next_thursday}18000CE")
    print()
    
    # Test 3: Show current date info
    print("Test 3: Current date information")
    now = datetime.now()
    print(f"Current Date: {now.strftime('%Y-%m-%d')}")
    print(f"Current Day: {now.strftime('%A')}")
    print(f"Days until next Thursday: {(3 - now.weekday()) % 7}")
    if (3 - now.weekday()) % 7 == 0:
        print("Today is Thursday!")
    print()
    
    # Test 4: Show different date formats
    print("Test 4: Different date formats")
    sample_dates = [
        "15-06-2025",
        "22-06-2025", 
        "29-06-2025"
    ]
    
    for date_str in sample_dates:
        try:
            date_obj = datetime.strptime(date_str, "%d-%m-%Y")
            formatted = date_obj.strftime('%y%b%d').upper()
            print(f"{date_str} → {formatted}")
        except ValueError as e:
            print(f"Error with {date_str}: {e}")

if __name__ == "__main__":
    test_weekly_expiry()
