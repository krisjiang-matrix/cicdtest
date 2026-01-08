import pandas as pd

class simple_moving_average_strategy:
    def __init__(self, short_window=40, long_window=100):
        self.short_window = short_window
        self.long_window = long_window

    def generate_signals(self, data):
        signals = pd.DataFrame(index=data.index)
        signals['signal'] = 0.0

        # Create short and long simple moving averages
        signals['short_mavg'] = data['close'].rolling(window=self.short_window, min_periods=1).mean()
        signals['long_mavg'] = data['close'].rolling(window=self.long_window, min_periods=1).mean()

        # Generate signals
        signals['signal'] = 1.0 * (signals['short_mavg'] > signals['long_mavg'])
        signals['positions'] = signals['signal'].diff()

        return signals