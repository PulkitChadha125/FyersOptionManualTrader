# Kishore Direct Option Value Based Trading Bot

A sophisticated automated options trading bot that integrates with the Fyers trading platform to execute options trades based on predefined strategies and market conditions.

## 🚀 Features

- **Automated Options Trading**: Executes buy/sell orders based on configurable entry, stop-loss, and target prices
- **Fyers Platform Integration**: Seamless integration with Fyers trading API for real-time market data and order execution
- **Flexible Trading Strategies**: Support for both monthly and weekly expiry options
- **Real-time Market Data**: WebSocket-based live market data streaming
- **Configurable Trading Parameters**: Easy-to-modify trading settings via CSV configuration
- **Automated Login**: Secure authentication using TOTP and PIN-based login
- **Comprehensive Logging**: Detailed order logs and trading activity tracking
- **Risk Management**: Built-in stop-loss and target-based exit strategies
- **Re-entry Logic**: Optional re-entry capability after stop-loss execution

## 📋 Prerequisites

- Python 3.8 or higher
- Fyers trading account with API access
- Valid API credentials and permissions
- Required Python packages (see requirements.txt)

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Kishore Direct Option Value Based"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure credentials**
   - Create `FyersCredentials.csv` with your Fyers API credentials
   - Ensure all required fields are populated

4. **Set up trading parameters**
   - Modify `TradeSettings.csv` with your desired trading symbols and parameters

## ⚙️ Configuration

### FyersCredentials.csv
Contains your Fyers API authentication details:
- `client_id`: Your Fyers API client ID
- `secret_key`: Your Fyers API secret key
- `redirect_uri`: OAuth redirect URI
- `FY_ID`: Your Fyers user ID
- `PIN`: Your trading PIN
- `totpkey`: TOTP secret key for 2FA

### TradeSettings.csv
Configure your trading strategy parameters:
- `Symbol`: Trading symbol (e.g., NIFTY, BANKNIFTY)
- `EXPIERY`: Option expiry date (DD-MM-YYYY format)
- `ExpType`: Expiry type (Monthly/Weekly)
- `OptionType`: Option type (CE for Call, PE for Put)
- `Strike`: Strike price
- `Quantity`: Number of lots to trade
- `EntryPrice`: Entry price threshold
- `Stoploss`: Stop-loss amount
- `Target`: Target profit amount
- `StartTime`: Trading start time (HH:MM:SS)
- `Stoptime`: Trading stop time (HH:MM:SS)
- `UseReentry`: Whether to allow re-entry after stop-loss (TRUE/FALSE)

## 🚀 Usage

1. **Start the trading bot**
   ```bash
   python main.py
   ```

2. **Monitor trading activity**
   - Check `OrderLog.txt` for real-time order execution logs
   - Monitor console output for strategy execution details

3. **Stop the bot**
   - Use Ctrl+C to gracefully stop the trading bot

## 🔧 Core Components

### main.py
- Main strategy execution logic
- Time-based trading rules
- Order management and risk control
- Integration with Fyers platform

### FyresIntegration.py
- Fyers API authentication and session management
- WebSocket data streaming
- Order placement and execution
- Market data handling

### Key Functions
- `main_strategy()`: Core trading strategy execution
- `get_user_settings()`: Load trading configuration
- `UpdateData()`: Update real-time market data
- `automated_login()`: Secure Fyers authentication

## 📊 Trading Strategy

The bot implements a value-based options trading strategy:

1. **Entry Conditions**: 
   - Current market price >= Entry price threshold
   - Within specified trading time window

2. **Exit Conditions**:
   - **Target**: When price reaches Entry + Target
   - **Stop-loss**: When price falls to Entry - Stop-loss

3. **Risk Management**:
   - Automatic stop-loss execution
   - Configurable re-entry logic
   - Time-based trading restrictions

## 📝 Logging

- **OrderLog.txt**: Records all order executions and trading decisions
- **Console Output**: Real-time strategy execution details
- **Error Handling**: Comprehensive exception handling with traceback

## ⚠️ Important Notes

- **Risk Warning**: Options trading involves significant risk. Use at your own discretion
- **Paper Trading**: Test thoroughly with paper trading before live execution
- **Market Hours**: Ensure trading within market hours and expiry dates
- **API Limits**: Be aware of Fyers API rate limits and restrictions
- **Backup**: Always maintain backup of configuration files

## 🔒 Security

- Store API credentials securely
- Never commit credentials to version control
- Use environment variables for sensitive data in production
- Regularly rotate API keys and credentials

## 🐛 Troubleshooting

### Common Issues
1. **Authentication Errors**: Verify credentials and TOTP setup
2. **Connection Issues**: Check internet connectivity and API endpoints
3. **Data Errors**: Ensure CSV files are properly formatted
4. **Time Issues**: Verify system time and timezone settings

### Debug Mode
Enable detailed logging by modifying log levels in the code.

## 📚 Dependencies

Key packages used:
- `fyers_apiv3`: Fyers trading API integration
- `pandas`: Data manipulation and CSV handling
- `polars`: High-performance data processing
- `websocket-client`: Real-time data streaming
- `pyotp`: TOTP authentication

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is for educational and personal use. Please ensure compliance with your local trading regulations and Fyers terms of service.

## ⚡ Performance

- **Real-time Execution**: Sub-second order execution
- **Efficient Data Processing**: Optimized for high-frequency trading
- **Memory Management**: Efficient handling of large datasets
- **Error Recovery**: Robust error handling and recovery mechanisms

## 🔮 Future Enhancements

- [ ] Multi-strategy support
- [ ] Advanced risk management
- [ ] Performance analytics dashboard
- [ ] Mobile app integration
- [ ] Machine learning-based predictions
- [ ] Portfolio optimization

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review logs for error details
3. Verify configuration settings
4. Consult Fyers API documentation

---

**Disclaimer**: This software is for educational purposes only. Trading involves risk, and past performance does not guarantee future results. Always consult with financial advisors before making investment decisions.
