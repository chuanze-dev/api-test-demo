import os
os.system('cls')

import pymysql

conn=pymysql.connect(
    host='localhost',
    user='root',
    password='123456',
    database='db01',      #项目的数据库
)

#生成游标（光标 cursor ）
cur=conn.cursor()
#通过游标，完成sql任务
with cur as c:
    c.execute('delete from t1')

    #方式一 固定值 硬编码
    c.execute('insert into t1 values(1,"a1")')
    #方式二 参数化 赋值  防止SQL注入
    # c.execute('insert into t1 values(%s,%s)',(2,'a2'))
    # c.execute('select %s from %s',('*'))
    c.execute('insert into t1 values(%s,%s)',(2,'a2'))
    # c.execute('select * from t1 where c2=%s',('""'))

    c.execute('select * from t1')
    #批量执行SQL语句
    c.executemany('insert into t1 values(%s,%s)',
                  [(3,'a3'),
                   (4,'a4')])
    c.execute('select * from t1')

    records=c.fetchall()
    for recordX in records:
        print(recordX)

#t提交后，关闭 连接
conn.commit()
conn.close()
