BAI TAP RABBITMQ - THONG BAO DANG KY MON

Cai dat:
  pip install pika

Chay RabbitMQ:
  docker run -d --name rabbit -p 5672:5672 -p 15672:15672 rabbitmq:4-management

Mo 4 terminal trong thu muc nay va chay:
  python email.py
  python tuition.py
  python timetable.py
  python registration.py

Hay khoi dong ca 3 subscriber it nhat mot lan truoc khi publish de queue duoc tao
va bind vao exchange.

Thu nghiem:
1) Dang ky 1 mon, ca 3 chuong trinh subscriber deu nhan duoc thong bao.
2) Tat tuition.py, dang ky 5 mon, bat lai tuition.py: queue durable va message
   persistent giu message cho den khi consumer xu ly (queue phai duoc tao/bind truoc).
3) Chon gui lai thong bao cu: notification_id giu nguyen; tuition.py dung SQLite
   voi notification_id la khoa chinh nen khong tinh tien trung lan hai.

RabbitMQ UI: http://localhost:15672 (guest / guest)
Don gia hoc phi minh hoa: 500.000 dong/tin chi.
