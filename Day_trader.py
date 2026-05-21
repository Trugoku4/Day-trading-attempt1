#Start of the code
#RGB values of the buy signal: 45, 213, 51
#RGB values of the sell signal: 207, 22, 22
#RGB values of the buy candle: 76, 175, 80
#RGB values of the sell candle: 225, 82, 82

#SCREEN MUST BE SPLIT USING OPERA GX MAXIMIZE SIDEVIEW FEATURE
#POS of top left corner of tradview: X=1087, Y=401
#POS of bottom right corner of tradeview: X=1679, Y=724
#POS of top left blofin (actual trading area): X=82, Y=230
#POS of bottom right of blowfin: X=972, Y=948

#Position of buy long button on blofin = (X=314, Y=675)
#Position of sell short button on blofin = (X=757, Y=681)

#Tradeview website https://www.tradingview.com/chart/Kk0gixmv/?symbol=BINANCE%3AAVAXUSDT
#Blofin website: https://blofin.com/futures/AVAX-USDT

import pyautogui
import time
from datetime import datetime

# Define regions (x, y [top left corner position], width, height [from top left corner])
region1 = (1087, 401, 592, 323)   # tradeview (drag window to top right)
region2 = (82, 230, 890, 718)   # Blofin or other trading thing (drag window to top left)

# When setting up the regions make it so that it's split window
print("Please open up the txt file that came with this\n\n")

while True:
    print("Please open up https://www.tradingview.com/chart/Kk0gixmv/?symbol=BINANCE%3AAVAXUSDT" \
    "and https://blofin.com/futures/AVAX-USDT in order to proceed. When you have type in true.")
    print("Have you opened the tabs?")
    answer = input().strip().lower()
    if answer == "true":
        break


print("Watching two regions:")
print(" Region1: (chart)", region1)
print(" Region2: (broker)", region2)
print("Press Ctrl+C in the terminal to stop.\n")

# These are the target RGB values you want to detect
BUY_SIGNAL = (45, 213, 51)   # Buy signal
SELL_SIGNAL = (207, 22, 22)   # Sell signal
BUY_CANDLE = (76, 175, 80)   # Buy candle
SELL_CANDLE = (225, 82, 82)    # Sell candle
targets = [BUY_SIGNAL, SELL_SIGNAL, BUY_CANDLE, SELL_CANDLE]

pyautogui.click(x=513, y=398)
time.sleep(10)
pyautogui.scroll(-1900)

while True:
    #------------------------------------------------------------
    #                        MODULE 1
    #------------------------------------------------------------
    screenshot1 = pyautogui.screenshot(region=region1)  # Take temporary screenshots of both regions
    pixels1 = screenshot1.load()    # Convert screenshot to a pixel-accessible object
    width1, height1 = screenshot1.size  # Get width/height of screenshot
    
    found_signal = None
    buy_candle_positions = []
    sell_candle_positions = []

    # Scan every pixel in the screenshot
    for x in range(width1):
        for y in range(height1):
            color = pixels1[x, y]

            if color == BUY_SIGNAL:
                found_signal = "BUY"
            elif color == SELL_SIGNAL:
                found_signal = "SELL"
            elif color == BUY_CANDLE:
                buy_candle_positions.append(region1[0] + x)
            elif color == SELL_CANDLE:
                sell_candle_positions.append(region1[0] + x)
                
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # ===============================
    # MODULE 2: ACT ON SIGNAL
    # ===============================
    if found_signal == "BUY":
        print(f"[{timestamp}] BUY signal detected!")
        pyautogui.click(x=314, y=675)

    elif found_signal == "SELL":
        print(f"[{timestamp}] SELL signal detected!")
        pyautogui.click(x=757, y=681)

    else:
        print(f"[{timestamp}] No signal detected.")




    # ===============================
    # MODULE 3: MAINTAIN CHART VIEW
    # ===============================
    all_candles = buy_candle_positions + sell_candle_positions
    if all_candles:
        rightmost_x = max(all_candles)
        right_edge_x = region1[0] + region1[2]
        edge_threshold = 50  # Distance (in pixels) before dragging

        if right_edge_x - rightmost_x < edge_threshold:
            print(f"Rightmost candle near edge — adjusting chart view...")
            chart_center_x = region1[0] + region1[2] // 2
            chart_center_y = region1[1] + region1[3] // 2
            pyautogui.moveTo(chart_center_x, chart_center_y)
            pyautogui.dragRel(-200, 0, duration=0.5)

    # ===============================
    # END OF LOOP
    # ===============================
    #CAN AND OR SHOULD BE REMOVED
    #These below need to be the end of the code to print the time, whether it was buy or sell, and testing along with a small timer
    
    # Wait 10 second before checking again
    time.sleep(10)

"""
    found_signal = None
    buy_candle_positions = []
    sell_candle_positions = []

    # Scan pixels for signals and candles
    for x in range(width):
        for y in range(height):
            color = pixels[x, y]

            if color == BUY_SIGNAL:
                found_signal = "BUY"
            elif color == SELL_SIGNAL:
                found_signal = "SELL"
            elif color == BUY_CANDLE:
                buy_candle_positions.append(region1[0] + x)
            elif color == SELL_CANDLE:
                sell_candle_positions.append(region1[0] + x)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ===============================
    # MODULE 2: ACT ON SIGNAL
    # ===============================
    if found_signal == "BUY":
        print(f"[{timestamp}] BUY signal detected!")
        buy_button_x = region2[0] + 200
        buy_button_y = region2[1] + 600
        pyautogui.click(buy_button_x, buy_button_y)

    elif found_signal == "SELL":
        print(f"[{timestamp}] SELL signal detected!")
        sell_button_x = region2[0] + 400
        sell_button_y = region2[1] + 600
        pyautogui.click(sell_button_x, sell_button_y)

    else:
        print(f"[{timestamp}] No signal detected.")

    # ===============================
    # MODULE 3: MAINTAIN CHART VIEW
    # ===============================
    all_candles = buy_candle_positions + sell_candle_positions
    if all_candles:
        rightmost_x = max(all_candles)
        right_edge_x = region1[0] + region1[2]
        edge_threshold = 50  # Distance (in pixels) before dragging

        if right_edge_x - rightmost_x < edge_threshold:
            print(f"Rightmost candle near edge — adjusting chart view...")
            chart_center_x = region1[0] + region1[2] // 2
            chart_center_y = region1[1] + region1[3] // 2
            pyautogui.moveTo(chart_center_x, chart_center_y)
            pyautogui.dragRel(-200, 0, duration=0.5)

    # ===============================
    # END OF LOOP
    # ===============================
    time.sleep(10)
"""