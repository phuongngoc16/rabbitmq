import json, uuid
from pathlib import Path
import pika

EXCHANGE = "course_registration"
HISTORY = Path("notifications.json")

def main():
    connection = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
    channel = connection.channel()
    channel.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)
    history = json.loads(HISTORY.read_text(encoding="utf-8")) if HISTORY.exists() else []
    try:
        while True:
            print("\n1. Dang ky mon moi\n2. Gui lai thong bao cu\n0. Thoat")
            choice = input("Chon: ").strip()
            if choice == "1":
                sid = input("Ma sinh vien: ").strip()
                subject = input("Ma mon hoc: ").strip()
                try:
                    credits = int(input("So tin chi: "))
                    if credits <= 0: raise ValueError
                except ValueError:
                    print("So tin chi phai la so nguyen duong."); continue
                msg = {"student_id": sid, "subject_id": subject,
                       "credits": credits, "notification_id": str(uuid.uuid4())}
                history.append(msg)
                HISTORY.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")
            elif choice == "2":
                if not history:
                    print("Chua co thong bao cu."); continue
                for i, m in enumerate(history, 1):
                    print(i, m["notification_id"], m["student_id"], m["subject_id"])
                try: msg = history[int(input("Chon so thu tu: ")) - 1]
                except (ValueError, IndexError):
                    print("Lua chon khong hop le."); continue
            elif choice == "0":
                break
            else:
                print("Lua chon khong hop le."); continue
            channel.basic_publish(exchange=EXCHANGE, routing_key="",
                body=json.dumps(msg, ensure_ascii=False),
                properties=pika.BasicProperties(delivery_mode=2, content_type="application/json"))
            print("[DANG KY] Da gui:", json.dumps(msg, ensure_ascii=False))
    finally:
        connection.close()

if __name__ == "__main__": main()
