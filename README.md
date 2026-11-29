## Лабораторна робота 7

Вебсервіс на Flask з базою даних SQLite.

Запуск сервера: python app.py

Адреса: http://127.0.0.1:5000

API:

* GET /tracks - список треків
* GET /tracks?q=Travis - пошук
* POST /tracks - додавання треку
* DELETE /tracks/1 - видалення за ID
* GET /report - статистика

Дані зберігаються у music.db.
Некоректний запит повертає HTTP 400.

\## Запуск сервера



Запускати з кореневої теки проєкту.



1\. Запустити Waitress:

&#x20;  python -m waitress --listen=127.0.0.1:8000 app:app



2\. В іншому терміналі запустити Cloudflare Tunnel:

&#x20;  cloudflared tunnel --url http://127.0.0.1:8000



