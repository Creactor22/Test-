import yfinance as yf
import requests

TOKEN = "8243418264:AAFCJM78v8_s6KQelxhW_LjxkRU8BHsOLL0"
CHAT_ID = "7159365473"

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": CHAT_ID, "text": text}
    requests.post(url, data=data)

# Spot BIST30 Hisseler
bist30_spot = [
    "AKBNK.IS","ARCLK.IS","ASELS.IS","BIMAS.IS","EKGYO.IS","EREGL.IS",
    "FROTO.IS","GARAN.IS","ISCTR.IS","KCHOL.IS","KOZAL.IS","PETKM.IS",
    "PGSUS.IS","SAHOL.IS","SISE.IS","TCELL.IS","THYAO.IS","TOASO.IS",
    "TUPRS.IS","VAKBN.IS","YKBNK.IS","ENKAI.IS","ALARK.IS","DOHOL.IS",
    "TTKOM.IS","HALKB.IS","OYAKC.IS","SASA.IS","HEKTS.IS"
]

# VİOP Kontratları (örnek: tüm vadeler 2026 için)
viop = [
    # Endeks
    "F_XU0300226","F_XU0300426","F_XU0300626","F_XU0300826","F_XU0301026","F_XU0301226",
    # SASA
    "F_SASA0226","F_SASA0426","F_SASA0626","F_SASA0826","F_SASA1026","F_SASA1226",
    # ODAS
    "F_ODAS0226","F_ODAS0426","F_ODAS0626","F_ODAS0826","F_ODAS1026","F_ODAS1226",
    # TUPRS
    "F_TUPRS0226","F_TUPRS0426","F_TUPRS0626","F_TUPRS0826","F_TUPRS1026","F_TUPRS1226",
    # SISE
    "F_SISE0226","F_SISE0426","F_SISE0626","F_SISE0826","F_SISE1026","F_SISE1226",
    # THYAO
    "F_THYAO0226","F_THYAO0426","F_THYAO0626","F_THYAO0826","F_THYAO1026","F_THYAO1226",
    # EREGL
    "F_EREGL0226","F_EREGL0426","F_EREGL0626","F_EREGL0826","F_EREGL1026","F_EREGL1226"
]

# Döviz ve Emtia Spot
fx_commodities = ["XAUUSD=X","XAUTRY=X","XAGUSD=X","USDTRY=X","EURTRY=X"]

# Kripto
crypto = ["BTC-USD","ETH-USD"]

# Tüm semboller
symbols = bist30_spot + viop + fx_commodities + crypto

# Ortalama periyotları
ma_periods = [21, 50, 100, 200]

for symbol in symbols:
    try:
        data = yf.download(symbol, interval="1d", period="1y")
        if data.empty:
            print(f"{symbol}: Veri yok, atlandı.")
            continue

        for ma in ma_periods:
            data[f"MA{ma}"] = data["Close"].rolling(ma).mean()
            if data[f"MA{ma}"].dropna().empty:
                continue

            last_close = data["Close"].dropna().iloc[-1].item()
            last_ma = data[f"MA{ma}"].dropna().iloc[-1].item()
            oran = abs(last_close - last_ma) / last_ma

            if oran < 0.01:
                send_message(f"{symbol} MA{ma}'e geldi! Son kapanış: {last_close:.2f}, MA{ma}: {last_ma:.2f}")
            else:
                print(f"{symbol}: Henüz MA{ma}'e gelmedi. (Close={last_close:.2f}, MA{ma}={last_ma:.2f})")

    except Exception as e:
        print(f"{symbol}: Hata oluştu → {e}")