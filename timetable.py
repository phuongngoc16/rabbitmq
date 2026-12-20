import json, pika
EXCHANGE, QUEUE = "course_registration", "timetable_queue"

def main():
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
    ch = conn.channel()
    ch.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)
    ch.queue_declare(queue=QUEUE, durable=True)
    ch.queue_bind(exchange=EXCHANGE, queue=QUEUE)
    courses = []
    def callback(channel, method, props, body):
        try:
            m = json.loads(body)
            courses.append(m)
            print(f"\n[THOI KHOA BIEU] Da them mon {m['subject_id']} "
                  f"cho SV {m['student_id']} ({m['credits']} tin chi).")
            print("Danh sach mon da nhan:")
            for i, item in enumerate(courses, 1):
                print(f"  {i}. {item['subject_id']} - {item['credits']} tin chi")
            channel.basic_ack(method.delivery_tag)
        except Exception as e:
            print("[THOI KHOA BIEU] Loi:", e)
            channel.basic_nack(method.delivery_tag, requeue=False)
    ch.basic_qos(prefetch_count=1)
    ch.basic_consume(queue=QUEUE, on_message_callback=callback, auto_ack=False)
    print("[THOI KHOA BIEU] Dang cho thong bao. Ctrl+C de dung.")
    try: ch.start_consuming()
    except KeyboardInterrupt: pass
    finally:
        if conn.is_open: conn.close()

if __name__ == "__main__": main()
