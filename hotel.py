import mysql.connector as db
from datetime import datetime

con = db.connect(user='root',password='Mysql@123',host='localhost',database='django25')

cur=con.cursor()

while True:
    print('Hotel Management System')
    print('1.Admin')
    print('2.User')
    print('3.Exit')

    choice=input('enter your choice:')
    if choice == '1':

        while True:
            print("Admin")
            print('1.Add room')
            print('2.View rooms')
            print('3.View bookings')
            print('4.Exit')

            choice = input('enter your choice:')
            if choice=='1':
                roomno=input('enter roomno:')
                roomtype=input('enter room type(single/double/deluxe/suite):')
                price=float(input('enter price:'))
                insert_sql=''' insert into room(roomno,roomtype,price) values(%s,%s,%s)'''
                cur.execute(insert_sql,(roomno,roomtype,price))
                con.commit()
                print('Room added sucessfully')
               
            elif choice=='2':
                cur.execute('select * from room')
                room=cur.fetchall()
                for row in room:
                    print(f"ID:{row[0]},no:{row[1]},type:{row[2]},price:{row[3]},status:{row[4]}")

            elif choice=='3':
                cur.execute('''
                   select b.bookingid, u.name, r.roomno, r.roomtype ,
                          b.checkin, b.checkout, b.bookingdate
                   from bookings b
                   join users u on b.userid=u.userid
                   join room r on b.roomid=r.roomid
                ''')
                bookings = cur.fetchall()
                for b in bookings:
                    print(f"bookingID:{b[0]},user:{b[1]},room:{b[2]},type:{b[3]},"
                          f"checkin:{b[4]},checkout:{b[5]},bookingdate{b[6]}")

            elif choice=='4':
                print('exiting admin')
                break

            else:
                print('invalid choice')

    elif choice=='2':
        while True:
            print('User')
            print('1.Register')
            print('2.View rooms')
            print('3.Book room')
            print('4.Cancel booking')
            print('5.Exit')

            choice=input('enter your choice:')

            if choice=='1':
                name=input('enter your name:')
                mobile=input('enter your mobile:')
                email=input('enter  your email:')
                insert_sql='''insert into users(name,mobile,email) values(%s,%s,%s)'''
                cur.execute(insert_sql,(name,mobile,email))
                con.commit()
                print('user registered successfully')

            elif choice=='2':
                cur.execute('select * from room')
                room=cur.fetchall()
                for r in room:
                    print(f'ID:{r[0]},no:{r[1]},type:{r[2]},price:{r[3]},status:{r[4]}')

            elif choice=='3':
                userid=int(input('enter your userid:'))
                roomid=int(input('enter your roomid:'))

                cur.execute('select status from room where roomid=%s',[roomid])
                status=cur.fetchone()

                if not status:
                    print('room not found')
                elif status[0]!='available':
                    print('room not available')
                else:
                    checkin=input('enter checkin date(yyyy-mm-dd):')
                    checkout=input('enter checkout date(yyyy-mm-dd):')
                    cur.execute('insert into bookings (userid,roomid,checkin,checkout) values(%s,%s,%s,%s)',
                                (userid,roomid,checkin,checkout))

                    cur.execute('update room set status="booked" where roomid=%s',[roomid,])
                    con.commit()
                    print('booking done')

            elif choice=='4':
                bookingid=int(input('enter your bookingid to cancel:'))
                cur.execute('select roomid from bookings where bookingid=%s',[bookingid,])
                room=cur.fetchone()

                if room:
                    roomid=room[0]
                    cur.execute('delete from bookings where bookingid=%s',[bookingid,])
                    cur.execute('update room set status="available" where roomid=%s',[roomid,])
                    con.commit()
                    print('booking is successfully cancelled')
                else:
                    print('booking not found')

            elif choice=='5':
                print('user exit')
                break
            else:
                print('invalid choice')

    elif choice=='3':
        print('Exiting from Hotel Management System')
        cur.close()
        con.close()
        break
    else:
        print('invalid choice')



















                
                            


