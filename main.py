import pandas as pd
import datetime  # full module
import polars as pl
import polars_talib as plta
import json
# from datetime import datetime, timedelta
import time
import traceback
import sys
from FyresIntegration import *

# https://api-t1.fyers.in/api/v3/generate-authcode?client_id=9Z1CPDN4XR-100&redirect_uri=https://www.google.co.in/&response_type=code&state=sample_state

def normalize_time_to_timeframe(current_time, timeframe_minutes):
    """
    Normalize time to the specified timeframe interval.
    
    Args:
        current_time: datetime object (current time)
        timeframe_minutes: int (timeframe in minutes, e.g., 5 for 5-minute intervals)
    
    Returns:
        datetime: normalized time rounded down to the nearest timeframe interval
    """
    # Calculate how many complete timeframe intervals have passed
    intervals_passed = current_time.minute // timeframe_minutes
    
    # Calculate the normalized minute (round down to nearest timeframe)
    normalized_minute = intervals_passed * timeframe_minutes
    
    # Create normalized time (set seconds and microseconds to 0)
    normalized_time = current_time.replace(
        minute=normalized_minute, 
        second=0, 
        microsecond=0
    )
    
    return normalized_time

def calculate_stop_loss_time(timeframe_minutes):
    """
    Calculate stop loss time by normalizing current time to timeframe and adding the timeframe.
    
    Args:
        timeframe_minutes: int (timeframe in minutes from FyersTf)
    
    Returns:
        datetime: stop loss time (normalized current time + timeframe)
    """
    current_time = datetime.now()
    
    # Normalize to the specified timeframe
    normalized_time = normalize_time_to_timeframe(current_time, timeframe_minutes)
    
    # Add the timeframe to get the stop loss time
    stop_loss_time = normalized_time + timedelta(minutes=timeframe_minutes)
    
    return stop_loss_time



def calculate_next_thursday_expiry():
    """
    Calculate next Thursday expiry date and format as {YY}{M}{dd}
    Returns: str - formatted expiry date (e.g., '25JUN15')
    """
    from datetime import datetime, timedelta
    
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

def get_api_credentials_Fyers():
    credentials_dict_fyers = {}
    try:
        df = pd.read_csv('FyersCredentials.csv')
        for index, row in df.iterrows():
            title = row['Title']
            value = row['Value']
            credentials_dict_fyers[title] = value
    except pd.errors.EmptyDataError:
        print("The CSV FyersCredentials.csv file is empty or has no data.")
    except FileNotFoundError:
        print("The CSV FyersCredentials.csv file was not found.")
    except Exception as e:
        print("An error occurred while reading the CSV FyersCredentials.csv file:", str(e))
    return credentials_dict_fyers

#get equity symbols
def get_equity_symbols():
    url = "https://public.fyers.in/sym_details/NSE_CM_sym_master.json"
    response = requests.get(url)
    data = response.json()
    df = pd.DataFrame.from_dict(data, orient='index')
    return df



def delete_file_contents(file_name):
    try:
        # Open the file in write mode, which truncates it (deletes contents)
        with open(file_name, 'w') as file:
            file.truncate(0)
        print(f"Contents of {file_name} have been deleted.")
    except FileNotFoundError:
        print(f"File {file_name} not found.")
    except Exception as e:
        print(f"An error occurred: {str(e)}")

          

def write_to_order_logs(message):
    with open('OrderLog.txt', 'a') as file:  # Open the file in append mode
        file.write(message + '\n')

def get_user_settings():
    global result_dict, instrument_id_list, Equity_instrument_id_list, Future_instrument_id_list, FyerSymbolList
    fyers_symbol=None
    from datetime import datetime
    import pandas as pd

    delete_file_contents("OrderLog.txt")

    try:
        csv_path = 'TradeSettings.csv'
        df = pd.read_csv(csv_path)
        df.columns = df.columns.str.strip()

        result_dict = {}
        
        FyerSymbolList = []

        for index, row in df.iterrows():
            symbol = row['Symbol']
            expiry = row['EXPIERY']  # Format: 29-05-2025
            ExpType=row['ExpType']
            OptionType=row['OptionType']
            Strike=row['Strike']
            print(f"symbol: {symbol}")
            print(f"ExpType: {ExpType}")
            print(f"OptionType: {OptionType}")
            print(f"Strike: {Strike}")
            print(f"expiry: {expiry}")

            if ExpType == "Monthly":
                expiry_date = datetime.strptime(expiry, '%d-%m-%Y')
    # Format as '25JUN'
                new_date_string = expiry_date.strftime('%y%b').upper()
                fyers_symbol = f"NSE:{symbol}{new_date_string}{Strike}{OptionType}"
                print(f"fyers_symbol: {fyers_symbol}")
            if ExpType == "Weekly":
                # For weekly options, construct symbol as SYMBOL + YY + M + DD + STRIKE + OPTIONTYPE
                # Example: NIFTY2590225000CE for 2025-09-02
                try:
                    expiry_date = datetime.strptime(expiry, "%d-%m-%Y")
                    year_yy = expiry_date.strftime('%y')              # e.g., '25'
                    month_m = str(int(expiry_date.strftime('%m')))     # e.g., '9' (no leading zero)
                    day_dd = expiry_date.strftime('%d')                # e.g., '02'
                    expiry_formatted = f"{year_yy}{month_m}{day_dd}"
                    print(f"Weekly expiry from CSV: {expiry_formatted}")
                    # Final desired format: NIFTY2590225000CE (no 'NSE:' prefix)
                    fyers_symbol = f"NSE:{symbol}{expiry_formatted}{Strike}{OptionType}"
                    print(f"fyers_symbol: {fyers_symbol}")
                except ValueError as e:
                    print(f"Invalid expiry date format: {expiry}. Error: {e}")

            # Create a unique key per row to support duplicate symbols (e.g., CE and PE rows for NIFTY)
            unique_key = f"{symbol}_{OptionType}_{Strike}"

            symbol_dict = {
                "Symbol": symbol, "unique_key": unique_key,
                "Expiry": expiry,"ExpType":row['ExpType'],"OptionType":row['OptionType']
                ,"Strike":row['Strike'],"EntryPrice":row['EntryPrice'],"Stoploss":row['Stoploss'],
                "Quantity": int(row['Quantity']),"StoplossValue":None,"TargetValue":None,# Add tick size to symbol dictionary
                "FyresSymbol":fyers_symbol,"FyresLtp":None,"Trade":None,
                "StartTime": datetime.strptime(row["StartTime"], "%H:%M:%S").time(),
                "StopTime": datetime.strptime(row["Stoptime"], "%H:%M:%S").time(),
                "Target":row['Target'],"UseReentry":row['UseReentry']
                
            
            }
            result_dict[symbol_dict["unique_key"]] = symbol_dict
            FyerSymbolList.append(symbol_dict["FyresSymbol"])
        print("result_dict: ", result_dict)
        print("-" * 50)
       

    except Exception as e:
        print("Error happened in fetching symbol", str(e))



def UpdateData():
    global result_dict

    for symbol, ltp in shared_data.items(): 
        for key, value in result_dict.items():
            if value.get('FyresSymbol') == symbol:
                value['FyresLtp'] = float(ltp)
                print(f"Updated {symbol} with LTP: {ltp}")
                break  # Optional: skip if you assume each symbol is unique
           



def main_strategy():
    try:
        end_date = datetime.now()
        start_date = end_date - timedelta(days=10)

        start_time_str = start_date.strftime("%b %d %Y 090000")
        end_time_str = end_date.strftime("%b %d %Y 153000")

        now = datetime.now()
        now_time = now.time()
        UpdateData()
        time.sleep(1)
        fetch_start = time.time()

        for unique_key, params in result_dict.items():
            # initialize loop-specific variables to avoid UnboundLocalError
            symbol_name = params["FyresSymbol"]
            print("symbol_name: ",symbol_name,"time: ",now_time)
            if not (params["StartTime"] <= now_time <= params["StopTime"]):
                continue

            print("Trade: ",params["Trade"])
            print("FyresLtp: ",params["FyresLtp"])
            print("EntryPrice: ",params["EntryPrice"])
            print("Stoploss: ",params["Stoploss"])
            print("unique_key: ",unique_key)
            print("-"*50)
            
            if  params["Trade"]==None and params["Trade"]!="NOMORETRADES" and params["FyresLtp"] >0 and params["FyresLtp"] >= params["EntryPrice"]:
                print(f"Buy {symbol_name} at {params['FyresLtp']}")
                place_order(symbol=params["FyresSymbol"],quantity=params["Quantity"],type=1,side=1,price=params["FyresLtp"])
                write_to_order_logs(f"Buy {symbol_name} at {params['FyresLtp']}")
                params["StoplossValue"]=params["FyresLtp"]-params["Stoploss"]
                params["TargetValue"]=params["FyresLtp"]+params["Target"]
                params["Trade"]="Buy"
                
            
            if params["Trade"]=="Buy" and params["FyresLtp"] >= params["TargetValue"] and params["FyresLtp"]>0:
                print(f"Target reached for {symbol_name} at {params['FyresLtp']}")
                place_order(symbol=params["FyresSymbol"],quantity=params["Quantity"],type=1,side=-1,price=params["FyresLtp"])
                write_to_order_logs(f"Target reached for {symbol_name} at {params['FyresLtp']}")
                params["Trade"]="NOMORETRADES"
                


            if params["FyresLtp"] >0 and params["FyresLtp"] <= params["Stoploss"] and params["Trade"]=="Buy":
                print(f"Stoploss executed for {symbol_name} at {params['FyresLtp']}")
                place_order(symbol=params["FyresSymbol"],quantity=params["Quantity"],type=1,side=-1,price=params["FyresLtp"])
                write_to_order_logs(f"Stoploss executed for {symbol_name} at {params['FyresLtp']}")
                if params["UseReentry"]==True:
                    params["Trade"]=None
                
                if params["UseReentry"]==False:
                    params["Trade"]="NOMORETRADES"
                
            

            
    except Exception as e:
        print("Error in main strategy:", str(e))
        traceback.print_exc()

if __name__ == "__main__":
    # # Initialize settings and credentials
    #   # <-- Add this line
    credentials_dict_fyers = get_api_credentials_Fyers()
    redirect_uri = credentials_dict_fyers.get('redirect_uri')
    client_id = credentials_dict_fyers.get('client_id')
    secret_key = credentials_dict_fyers.get('secret_key')
    grant_type = credentials_dict_fyers.get('grant_type')
    response_type = credentials_dict_fyers.get('response_type')
    state = credentials_dict_fyers.get('state')
    TOTP_KEY = credentials_dict_fyers.get('totpkey')
    FY_ID = credentials_dict_fyers.get('FY_ID')
    PIN = credentials_dict_fyers.get('PIN')
        # Automated login and initialization steps
    automated_login(client_id=client_id, redirect_uri=redirect_uri, secret_key=secret_key, FY_ID=FY_ID,
                                        PIN=PIN, TOTP_KEY=TOTP_KEY)
    get_user_settings()


        # Initialize Market Data API
    fyres_websocket(FyerSymbolList)
    time.sleep(5)
    while True:
            now =   datetime.now()   
            print(f"\nStarting main strategy at {datetime.now()}")
            main_strategy()
         
    
