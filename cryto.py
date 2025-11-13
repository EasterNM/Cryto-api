import requests

def get_crypto_price(coin_id):
    """
    ฟังก์ชันสำหรับดึงข้อมูลราคา Crypto จาก CoinGecko API
    """
    
    # CoinGecko API endpoint (ฟรี ไม่ต้อง API key)
    url = f"https://api.coingecko.com/api/v3/simple/price"
    
    # ใส่ parameters
    params = {
        'ids': coin_id,
        'vs_currencies': 'usd',
        'include_market_cap': 'true',
        'include_24hr_change': 'true'
    }
    
    # ใส่ User-Agent (เป็น practice ที่ดี)
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'
    }
    
    try:
        response = requests.get(url, params=params, headers=headers, timeout=10)
        
        # ตรวจสอบว่า API คืนค่า error หรือไม่
        response.raise_for_status() 
        
        # แปลง JSON
        data = response.json()
        
        # ตรวจสอบว่า coin_id ที่ขอมีข้อมูลหรือไม่
        if not data or coin_id not in data:
            print(f"Error: ไม่พบเหรียญ '{coin_id}'. โปรดลองชื่ออื่น (เช่น 'bitcoin', 'ethereum')")
            return None
        
        return data[coin_id]
        
    except requests.exceptions.HTTPError as err:
        if err.response.status_code == 404:
            print(f"Error: ไม่พบเหรียญ '{coin_id}'")
        else:
            print(f"Error: API ส่งข้อผิดพลาดกลับมา (Error Code: {err.response.status_code})")
        return None
    except requests.exceptions.Timeout:
        print(f"Error: การเชื่อมต่อหมดเวลา (Timeout)")
        return None
    except requests.exceptions.RequestException as e:
        # ปัญหา Network
        print(f"Error: ไม่สามารถเชื่อมต่อ API ได้ ({e})")
        return None
    except (KeyError, ValueError) as e:
        # ถ้าโครงสร้าง JSON เปลี่ยนไป
        print(f"Error: ข้อมูลจาก API ไม่ถูกต้อง ({e})")
        return None

def display_crypto_price(coin_id, coin_data):
    """
    ฟังก์ชันสำหรับแสดงผลข้อมูลเหรียญ (CoinGecko format)
    """
    try:
        # ดึงข้อมูลจาก Dictionary (CoinGecko format)
        price_usd = float(coin_data['usd'])
        change_percent_24hr = float(coin_data['usd_24h_change'])

        # --- จัดรูปแบบการแสดงผล ---
        
        # จัดรูปแบบราคาให้มี , และ ทศนิยม 2 ตำแหน่ง (เช่น $60,000.00)
        price_str = f"${price_usd:,.2f}" 
        
        # จัดรูปแบบ % การเปลี่ยนแปลง
        change_str = f"{change_percent_24hr:,.2f}%"
        
        # ใส่ Emoji 📈 หรือ 📉
        if change_percent_24hr > 0:
            change_str = f"📈 +{change_str}"
        elif change_percent_24hr < 0:
            change_str = f"📉 {change_str}" # เครื่องหมายลบจะมาจากตัวเลขอยู่แล้ว
        else:
            change_str = f"📊 {change_str}"

        # แสดงผล
        print("-" * 35)
        print(f"💰 ราคาสำหรับ: {coin_id.upper()}")
        print(f"   ราคาปัจจุบัน: {price_str} USD")
        print(f"   เปลี่ยนแปลง (24 ชม.): {change_str}")
        print("-" * 35)
        
    except KeyError:
        print("Error: ข้อมูลที่ได้รับจาก API ไม่สมบูรณ์")
    except ValueError:
        print("Error: ข้อมูลตัวเลขที่ได้รับจาก API ไม่ถูกต้อง")


# --- ส่วนหลักของโปรแกรม (Main Program) ---
if __name__ == "__main__":
    # 1. รับชื่อเหรียญ
    # .strip() ลบช่องว่างหน้า-หลัง
    # .lower() แปลงเป็นตัวพิมพ์เล็ก (เพราะ API นี้เป็น case-sensitive)
    
    print("--- CoinCap Crypto Price Checker ---")
    print("! โปรดป้อนเป็น ID ของเหรียญ (เช่น bitcoin, ethereum, dogecoin)")
    
    coin_id = input("ป้อนชื่อเหรียญ: ").strip().lower()
    
    if not coin_id:
        print("คุณไม่ได้ป้อนชื่อเหรียญ")
    else:
        # 2. ดึงข้อมูล
        data = get_crypto_price(coin_id)
        
        # 3. ถ้าดึงข้อมูลสำเร็จ ก็แสดงผล
        if data:
            display_crypto_price(coin_id, data)