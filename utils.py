class download_mt5:

    @staticmethod
    def get_m5(symbol="EURUSD", start=0, end=5000):

        import MetaTrader5 as mt5
        import pandas as pd

        if not mt5.initialize():
            print("failed to initialize mt5")
            return "MT5 initialization failed"
        rates = mt5.copy_rates_from_pos(symbol, mt5.TIMEFRAME_M5, start, end)
        data = pd.DataFrame(rates)
        data['time'] = pd.to_datetime(data['time'], unit='s')
        data = data.set_index(data['time'])
        data = data.drop('time', axis=1)
        data['time'] = pd.to_datetime(data['time'], unit='s')
        data = data.set_index(data['time'])
        data = data.drop('time', axis=1)
        return data