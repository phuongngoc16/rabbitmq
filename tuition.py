import json, sqlite3, pika
EXCHANGE, QUEUE = "course_registration", "tuition_queue"
PRICE = 500000

def main():
    db = sqlite3.connect("tuition.db")
    db.execute("""CREATE TABLE IF NOT EXISTS processed (
        notification_id TEXT PRIMARY KEY, student_id TEXT, subject_id TEXT,
        credits INTEGER, amount INTEGER)""")
    db.commit()
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
    ch = conn.channel()
    ch.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)
    ch.queue_declare(queue=QUEUE, durable=True)
    ch.queue_bind(exchange=EXCHANGE, queue=QUEUE)
    def callback(channel, method, props, body):
        try:
            m = json.loads(body)
            amount = int(m["credits"]) * PRICE
            cur = db.execute("INSERT OR IGNORE INTO processed VALUES (?, ?, ?, ?, ?)",
                (m["notification_id"], m["student_id"], m["subject_id"], m["credits"], amount))
            db.commit()
            if cur.rowcount:
                print(f"\n[HOC PHI] SV {m['student_id']} dang ky {m['subject_id']}: "
                      f"{m['credits']} tin chi x {PRICE:,} = {amount:,} dong")
            else:
                print(f"\n[HOC PHI] Thong bao {m['notification_id']} da xu ly, khong cong lai.")
            channel.basic_ack(method.delivery_tag)
        except Exception as e:
            print("[HOC PHI] Loi:", e)
            channel.basic_nack(method.delivery_tag, requeue=False)
    ch.basic_qos(prefetch_count=1)
    ch.basic_consume(queue=QUEUE, on_message_callback=callback, auto_ack=False)
    print("[HOC PHI] Dang cho thong bao. Ctrl+C de dung.")
    try: ch.start_consuming()
    except KeyboardInterrupt: pass
    finally:
        if conn.is_open: conn.close()
        db.close()

if __name__ == "__main__": main()
