import streamlit as st
import pandas as pd
import requests
import time

# Website Interface
st.set_page_config(page_title="Maza Trading Dashboard", layout="wide")
st.title("📊 Maza Personal Stock Scanner")

# Sidebar - Token taknya sathi
token = st.sidebar.text_input("Upstox Access Token Taka", type="password")
scan_btn = st.sidebar.button("Scan Stocks Now")

if scan_btn:
    if not token:
        st.error("Arey! Agodar Access Token tar taka.")
    else:
        df = pd.read_csv('nse_instruments.csv')
        results = []
        progress = st.progress(0)
        
        st.info("Scanning suru aahe... thoda thamba.")
        
        for i, row in df.iterrows():
            name = row['tradingsymbol']
            key = row['instrument_key'].replace("|", ":")
            
            # Progress bar update
            progress.progress((i + 1) / len(df))
            
            try:
                url = f'https://api.upstox.com/v2/market-quote/quotes?instrument_key={key}'
                headers = {'Authorization': f'Bearer {token}', 'Accept': 'application/json'}
                res = requests.get(url, headers=headers).json()
                
                if 'data' in res and key in res['data']:
                    d = res['data'][key]
                    lp = d['last_price']
                    vol = d['volume']
                    avg = d['average_price']
                    
                    # TUMCHE MATHS LOGIC
                    if lp > avg and vol > 1000000:
                        results.append({"Stock": name, "Price": lp, "Volume": vol, "Status": "Bullish 🔥"})
                
                time.sleep(0.1) # API limit
            except:
                continue
        
        if results:
            st.success(f"{len(results)} Stocks Sapdle!")
            st.dataframe(pd.DataFrame(results), use_container_width=True)
        else:
            st.warning("Maths madhe ek hi stock basla nahi.")