import qrcode

url = "http://127.0.0.1:8000"
qrcode.make(url).save("ai_law_assist_qr.png")
