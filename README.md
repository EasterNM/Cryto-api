# 💰 ตรวจสอบราคา Crypto (CoinGecko Price Checker)

โปรแกรมตรวจสอบราคาสกุลเงินดิจิทัล (Cryptocurrency) แบบเรียลไทม์ โดยใช้ CoinGecko API

## 📋 คุณสมบัติหลัก

- ✅ ดึงข้อมูลราคา Crypto แบบเรียลไทม์
- ✅ แสดงอัตราการเปลี่ยนแปลง 24 ชั่วโมง
- ✅ ใช้ CoinGecko API ฟรี (ไม่ต้องใช้ API Key)
- ✅ รองรับเหรียญคริปโตที่หลากหลาย
- ✅ ใช้ Emoji 📈📉 เพื่อแสดงการเพิ่ม/ลด
- ✅ ข้อความเป็นภาษาไทย

## 🔧 ความต้องการของระบบ

- Python 3.7 ขึ้นไป
- ไลบรารี่ `requests`
- การเชื่อมต่ออินเทอร์เน็ต

## 📦 การติดตั้ง

### 1. ติดตั้ง Python (ถ้ายังไม่ได้ติดตั้ง)

ดาวน์โหลดจาก: https://www.python.org/downloads/

### 2. ติดตั้ง Requests Library

```bash
pip install requests
```

### 3. ดาวน์โหลดโปรแกรม

```bash
git clone <repository-url>
cd "Cryto api"
```

## 🚀 วิธีใช้

### เรียกใช้โปรแกรม

```bash
python cryto.py
```

### ตัวอย่างการใช้งาน

```
--- CoinCap Crypto Price Checker ---
! โปรดป้อนเป็น ID ของเหรียญ (เช่น bitcoin, ethereum, dogecoin)
ป้อนชื่อเหรียญ: bitcoin
-----------------------------------
💰 ราคาสำหรับ: BITCOIN
   ราคาปัจจุบัน: $102,264.00 USD
   เปลี่ยนแปลง (24 ชม.): 📉 -1.04%
-----------------------------------
```

## 📝 ตัวอย่างเหรียญคริปโตที่สนับสนุน

| ชื่อเหรียญ | ID |
|-----------|-----|
| Bitcoin | bitcoin |
| Ethereum | ethereum |
| Dogecoin | dogecoin |
| Ripple | ripple |
| Cardano | cardano |
| Polkadot | polkadot |
| Litecoin | litecoin |
| Monero | monero |

### ค้นหาเหรียญอื่น ๆ

เยี่ยมชมเว็บไซต์ CoinGecko: https://www.coingecko.com/

## 📖 โครงสร้างโปรแกรม

### ฟังก์ชัน `get_crypto_price(coin_id)`

ดึงข้อมูลราคาเหรียญจาก CoinGecko API

**พารามิเตอร์:**
- `coin_id` (str): ID ของเหรียญที่ต้องการ (เช่น 'bitcoin', 'ethereum')

**ส่งคืน:**
- Dictionary ที่มีข้อมูลราคา หรือ `None` ถ้าเกิดข้อผิดพลาด

**การจัดการข้อผิดพลาด:**
- HTTPError - ข้อผิดพลาดจากเซิร์ฟเวอร์
- Timeout - การเชื่อมต่อหมดเวลา
- RequestException - ปัญหาการเชื่อมต่อเครือข่าย
- KeyError/ValueError - ข้อมูล JSON ไม่ถูกต้อง

### ฟังก์ชัน `display_crypto_price(coin_id, coin_data)`

แสดงผลข้อมูลราคาเหรียญแบบมีการจัดรูปแบบ

**พารามิเตอร์:**
- `coin_id` (str): ID ของเหรียญ
- `coin_data` (dict): ข้อมูลที่ได้จาก API

**ข้อมูลที่แสดง:**
- ชื่อเหรียญ
- ราคาปัจจุบัน (เป็น USD)
- อัตราการเปลี่ยนแปลง 24 ชั่วโมง

## 🔌 API ที่ใช้

### CoinGecko API v3

- **URL**: `https://api.coingecko.com/api/v3/simple/price`
- **ประเภท**: RESTful API
- **ค่าใช้งาน**: ฟรี (ไม่ต้อง API Key)
- **ข้อจำกัด**: 10-50 requests/นาที (ฟรี)

### พารามิเตอร์ที่ส่ง

```json
{
  "ids": "bitcoin",
  "vs_currencies": "usd",
  "include_market_cap": "true",
  "include_24hr_change": "true"
}
```

### รูปแบบการตอบสนอง

```json
{
  "bitcoin": {
    "usd": 102264.00,
    "usd_market_cap": 2015820000000,
    "usd_24h_change": -1.04
  }
}
```

## ⚠️ การแก้ไขปัญหาทั่วไป

### ปัญหา: ไม่สามารถเชื่อมต่อ API ได้

**สาเหตุ:**
- ไม่มีการเชื่อมต่ออินเทอร์เน็ต
- DNS ไม่สามารถแก้ไขชื่อโดเมน
- Firewall บล็อกการเชื่อมต่อ

**วิธีแก้:**
1. ตรวจสอบการเชื่อมต่ออินเทอร์เน็ต
2. ลองใช้ VPN (ถ้ามี)
3. ตรวจสอบการตั้งค่า Firewall

### ปัญหา: ไม่พบเหรียญ

**สาเหตุ:**
- พิมพ์ชื่อเหรียญผิด
- เหรียญดังกล่าวไม่มีอยู่ใน CoinGecko

**วิธีแก้:**
1. ตรวจสอบการสะกดชื่อเหรียญ
2. เยี่ยมชมเว็บไซต์ CoinGecko เพื่อหาชื่อที่ถูกต้อง

### ปัญหา: KeyError หรือข้อมูลไม่สมบูรณ์

**สาเหตุ:**
- โครงสร้าง API เปลี่ยนไป
- ข้อมูลจาก API ไม่สมบูรณ์

**วิธีแก้:**
- อัปเดตโปรแกรมเป็นเวอร์ชันล่าสุด

## 🛠️ การพัฒนาเพิ่มเติม

### แนวทางการพัฒนา

1. **เพิ่มหน้าที่ใหม่:**
   - ดึงข้อมูล market cap
   - แสดงอันดับด้วย

2. **ปรับปรุง UI:**
   - บันทึกข้อมูลลงไฟล์
   - สร้างกราฟแสดงแนวโน้ม

3. **เพิ่มเหรียญหลายตัว:**
   - ค้นหาหลายเหรียญพร้อมกัน

4. **สร้าง GUI:**
   - ใช้ Tkinter หรือ PyQt

## 📄 โค้ดตัวอย่าง

```python
import requests

# ตัวอย่างการดึงข้อมูลโดยตรง
coin_id = "ethereum"
url = f"https://api.coingecko.com/api/v3/simple/price"
params = {
    'ids': coin_id,
    'vs_currencies': 'usd',
    'include_24hr_change': 'true'
}

response = requests.get(url, params=params, timeout=10)
data = response.json()

print(f"ราคา {coin_id}: ${data[coin_id]['usd']:.2f}")
print(f"เปลี่ยนแปลง 24h: {data[coin_id]['usd_24h_change']:.2f}%")
```

## 📚 แหล่งข้อมูลเพิ่มเติม

- [CoinGecko API Documentation](https://docs.coingecko.com/reference/introduction)
- [Python Requests Library](https://requests.readthedocs.io/)
- [Python Official Documentation](https://docs.python.org/3/)

## 📝 ใบอนุญาต

โปรแกรมนี้ใช้ API ของ CoinGecko ซึ่งเป็นสาธารณะและฟรี

## 👨‍💻 ผู้พัฒนา

สร้างโดยผู้ใช้ด้วย Python 3.13

## 📞 การติดต่อและสนับสนุน

หากมีปัญหาหรือข้อเสนอแนะ:
- ตรวจสอบ Issues
- ติดต่อผู้พัฒนา

---

**อัปเดตล่าสุด**: 13 พฤศจิกายน 2025

**เวอร์ชัน**: 2.0 (CoinGecko API)
# Cryto-api
