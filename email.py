import json, pika
EXCHANGE, QUEUE = "course_registration", "email_queue"

def main():
    conn = pika.BlockingConnection(pika.ConnectionParameters("localhost"))
    ch = conn.channel()
    ch.exchange_declare(exchange=EXCHANGE, exchange_type="fanout", durable=True)
    ch.queue_declare(queue=QUEUE, durable=True)
    ch.queue_bind(exchange=EXCHANGE, queue=QUEUE)
    def callback(channel, method, props, body):
        try:
            m = json.loads(body)
            print(f"\n[EMAIL] Da gui email cho SV {m['student_id']} "
                  f"ve mon {m['subject_id']} ({m['credits']} tin chi).")
            print("Ma thong bao:", m["notification_id"])
            channel.basic_ack(method.delivery_tag)
        except Exception as e:
            print("[EMAIL] Loi:", e)
            channel.basic_nack(method.delivery_tag, requeue=False)
    ch.basic_qos(prefetch_count=1)
    ch.basic_consume(queue=QUEUE, on_message_callback=callback, auto_ack=False)
    print("[EMAIL] Dang cho thong bao. Ctrl+C de dung.")
    try: ch.start_consuming()
    except KeyboardInterrupt: pass
    finally:
        if conn.is_open: conn.close()

if __name__ == "__main__": main()
