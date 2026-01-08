from strategy import simple_moving_average_strategy

def test_generate_signals():
    import pandas as pd
    import numpy as np

    # Create a sample DataFrame with closing prices
    dates = pd.date_range('20230101', periods=10)
    data = pd.DataFrame(index=dates)
    data['close'] = [10, 11, 12, 11, 13, 14, 15, 14, 16, 17]

    # Initialize the strategy
    sma_strategy = simple_moving_average_strategy(short_window=3, long_window=5)

    # Generate signals
    signals = sma_strategy.generate_signals(data)

    # Expected signals based on the sample data
    expected_signals = pd.DataFrame(index=dates)
    expected_signals['signal'] = [0.0, 0.0, 0.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]
    expected_signals['short_mavg'] = data['close'].rolling(window=3, min_periods=1).mean()
    expected_signals['long_mavg'] = data['close'].rolling(window=5, min_periods=1).mean()
    expected_signals['positions'] = expected_signals['signal'].diff()
    # Assert that the generated signals match the expected signals
    pd.testing.assert_frame_equal(signals, expected_signals)