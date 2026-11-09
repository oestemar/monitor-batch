# テスト用試作
## batch試作
### 概要
下記のようなものを一旦作って動かしてみる
URLを収集する
https://membership-management-system-production.up.railway.app/
https://addressbook-production-d76e.up.railway.app/
https://selfdrinkbar-system-production.up.railway.app/
https://shopping-sight-production.up.railway.app/

https://db-framework-tests-production.up.railway.app/ Flask-SQLite-nativeSQL
https://db-framework-tests-production-df88.up.railway.app/ Flask-SQLite-SQLAlchemy
https://db-framework-tests-production-6106.up.railway.app/ FastAPI-SQLite-nativeSQL
https://db-framework-tests-production-e24c.up.railway.app/ FastAPI-SQLite-SQLAlchemy
https://db-framework-tests-production-63b3.up.railway.app/ Django-SQLite
https://db-framework-tests-production-4880.up.railway.app/ Flask-MySQL-native SQL
https://db-framework-tests-production-1d95.up.railway.app/ Flask-MySQL-SQLAlchemy
https://db-framework-tests-production-47f7.up.railway.app/ FastAPI-MySQL-native SQL
https://db-framework-tests-production-f397.up.railway.app/ FastAPI-MySQL-SQLAlchemy
https://db-framework-tests-production-0604.up.railway.app/ Django-MySQL
https://db-framework-tests-production-7533.up.railway.app/ Flask-PostgreSQL-native SQL
https://db-framework-tests-production-70e6.up.railway.app/ Flask-PostgreSQL-SQLAlchemy
https://db-framework-tests-production-39bb.up.railway.app/ FastAPI-PostgreSQL-native SQL
https://db-framework-tests-production-3a41.up.railway.app/ FastAPI-PostgreSQL-SQLAlchemy
https://db-framework-tests-production-6732.up.railway.app/ Django-PostgreSQL
https://addressbooksystem-production.up.railway.app/ 

```
import requests

urls = [
https://membership-management-system-production.up.railway.app/
https://addressbook-production-d76e.up.railway.app/
https://selfdrinkbar-system-production.up.railway.app/
https://shopping-sight-production.up.railway.app/

https://db-framework-tests-production.up.railway.app/ Flask-SQLite-nativeSQL
https://db-framework-tests-production-df88.up.railway.app/ Flask-SQLite-SQLAlchemy
https://db-framework-tests-production-6106.up.railway.app/ FastAPI-SQLite-nativeSQL
https://db-framework-tests-production-e24c.up.railway.app/ FastAPI-SQLite-SQLAlchemy
https://db-framework-tests-production-63b3.up.railway.app/ Django-SQLite
https://db-framework-tests-production-4880.up.railway.app/ Flask-MySQL-native SQL
https://db-framework-tests-production-1d95.up.railway.app/ Flask-MySQL-SQLAlchemy
https://db-framework-tests-production-47f7.up.railway.app/ FastAPI-MySQL-native SQL
https://db-framework-tests-production-f397.up.railway.app/ FastAPI-MySQL-SQLAlchemy
https://db-framework-tests-production-0604.up.railway.app/ Django-MySQL
https://db-framework-tests-production-7533.up.railway.app/ Flask-PostgreSQL-native SQL
https://db-framework-tests-production-70e6.up.railway.app/ Flask-PostgreSQL-SQLAlchemy
https://db-framework-tests-production-39bb.up.railway.app/ FastAPI-PostgreSQL-native SQL
https://db-framework-tests-production-3a41.up.railway.app/ FastAPI-PostgreSQL-SQLAlchemy
https://db-framework-tests-production-6732.up.railway.app/ Django-PostgreSQL
https://addressbooksystem-production.up.railway.app/
]

for url in urls:

    try:
        r = requests.get(url, timeout=10)

        if r.status_code == 200:
            print(f"OK : {url}")

        else:
            print(f"NG : {url} [{r.status_code}]")

    except Exception as e:
        print(f"ERROR : {url}")
        print(e)
```