import mysql.connector

mydb=mysql.connector.connect(
    host='localhost',
    user='root',
    password='123456789',
    database='car_showroom')

mycursor=mydb.cursor()


def billing():
    ucompany=input("Enter the Company Name: ").upper()
    ucar_name=input("Enter the Car Name: ").upper()

    mycursor.execute("select * from cars where company=%s and car_name=%s",(ucompany,ucar_name))
    myresult=mycursor.fetchone()

    if myresult:

        buyer=input("Enter the Buyer's Name: ").upper()
        dob=input("Enter the Date of Billing: ")

        mycursor.execute("select price,down_payment from cars where company=%s and car_name=%s",(ucompany,ucar_name))
        myresult=mycursor.fetchone()

        price=myresult[0]
        car_down_payment=myresult[1]

        payment=int(input("Select Mode of Payment: \n 1)Cash \n 2)EMI \n INPUT:-> "))

        down_payment=0
        duration_months=0
        rate_of_intrest=0
        loan_amount=0
        intrest_amount=0
        monthly_emi=0

        if payment==1:
            payment_mode="CASH"
            amount=price

        elif payment==2:
            payment_mode="EMI"
            print("Select your prefrence")

            mycursor.execute("select down_payment from cars where company=%s and car_name=%s",(ucompany,ucar_name))
            down_payment_result=mycursor.fetchall()

            for x in down_payment_result:
                print(" 1) 50%Down Payment+11%Intrest: ",int(x[0]))

            mycursor.execute("select other_option from cars where company=%s and car_name=%s",(ucompany,ucar_name))
            other_option_result=mycursor.fetchall()

            for x in other_option_result:
                print("2) 40% Down Payment+13%Intrest: ",int(x[0]))

            choice=int(input("Enter the choice: "))

            if choice==1:
                rate_of_intrest=11
                down_payment=int(input("Enter the Down_payment by Buyer: "))
                loan_amount=price-down_payment
                duration_months=int(input("Enter the months of loans: "))

            elif choice==2:
                rate_of_intrest=13
                down_payment=int(input("Enter the Down_payment"))
                loan_amount=price-down_payment
                duration_months=int(input("Enter the months of loans: "))

            else:
                print("WRONG CHOICE")
                return

            if duration_months<=0 or down_payment<0 or down_payment>=price:
                print("INVALID PAYMENT DETAILS")
                return

            intrest_amount=loan_amount*rate_of_intrest*duration_months/(100*12)
            monthly_emi=(loan_amount+intrest_amount)/duration_months
            amount=down_payment+loan_amount+intrest_amount

        else:
            print("WRONG PAYMENT MODE")
            return

        #________________________ BILL PRINTING ________________________

        print("\n")
        print(60*"-")
        print("\t\t CAR SHOWROOM BILL")
        print(60*"-")

        print("Buyer's Name: ",buyer)
        print("Company Name: ",ucompany)
        print("Car Name: ",ucar_name)
        print("Date of Billing: ",dob)

        print(60*"-")

        print("Payment Mode: ",payment_mode)
        print("Car Price: ₹",price)
        print("Down Payment: ₹",down_payment)
        print("Loan Amount: ₹",loan_amount)
        print("Duration: ",duration_months,"Months")
        print("Rate of Interest: ",rate_of_intrest,"%")
        print("Interest Amount: ₹",intrest_amount)
        print("Monthly EMI: ₹",monthly_emi)

        print(60*"-")
        print("TOTAL AMOUNT: ₹",amount)

        print(60*"-")
        print("\t THANK YOU FOR VISITING!")
        print(60*"-")

        #________________________ DATABASE INSERTION ________________________

        choice=input("FINALIZE BILL: \n YES or NO \n INPUT:->").lower()

        if choice=='yes':

            abc="""insert into billing
            (buyer_name,company,car_name,payment_mode,date_of_billing,amount,
            down_payment,duration_months,rate_of_intrest,loan_amount,intrest_amount,monthly_emi)
            values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

            values=(buyer,ucompany,ucar_name,payment_mode,dob,amount,
                    down_payment,duration_months,rate_of_intrest,loan_amount,
                    intrest_amount,monthly_emi)

            mycursor.execute(abc,values)
            mydb.commit()

            purchase_id=mycursor.lastrowid

            print("Billing Successfully Saved!")
            print("Purchase ID: ",purchase_id)

            mycursor.execute("update billing set status='okay' where id=%s",(purchase_id,))
            mydb.commit()

        else:
            print(25*'-','THANKYOU FOR VISITING',25*'-')

    else:
        print("\t\tSorry We dont have this Car Available")


while True:

    print("--------------------------WELCOME TO THE SHOWROOM-----------------------")

    choice=int(input("SELECT USER: \n 1)Admin \n 2)Employee \n Input:-> "))

    #___________________________________ADMIN SECTION_____________________________________

    if choice==1:

        password=input("ENTER THE PASSWORD: ")

        if password=='admin':

            print(50*'-')
            print("\t\t Welcome BOSS ")
            print(50*'-')

            print("Select your choice: ")

            choice=int(input(" 1) View Cars \n 2)Add Car \n 3)Billing \n 4)View Accounts \n 5)Cancel Order \n 6)View Sales(Present Year) \n 7)Not SOLD (year) \n 8)Not SOLD(MONTH) \n 9)Stock Update \n 10)Orders_Request \n 11)EXIT \n Enter your choice:"))

            #_______________________________________________________________________

            if choice==1:

                second_choice=int(input("Select way of searching \n 1)Company name \n 2)Fuel type \n 3)ALL"))

                if second_choice==1:
                    ucompany_name=input("Enter the Company Name: ")

                    mycursor.execute("select * from cars where company=%s order by company ASC",(ucompany_name,))
                    myresult=mycursor.fetchall()

                    for x in myresult:
                        x=list(x)
                        print(str(x).replace(',','|'))
                        print(50*'-')

                elif second_choice==2:
                    ufuel_type=input("Enter the Fuel Type: ")

                    mycursor.execute("select * from cars where fuel_type=%s order by company ASC",(ufuel_type,))
                    myresult=mycursor.fetchall()

                    for x in myresult:
                        x=list(x)
                        print(str(x).replace(',','|'))
                        print(50*'-')

                elif second_choice==3:
                    mycursor.execute("select * from cars order by company ASC")
                    myresult=mycursor.fetchall()

                    for x in myresult:
                        x=list(x)
                        print(str(x).replace(',','|'))
                        print(50*'-')

                else:
                    print("WRONG CHOICE")

            #_______________________________________________________________________

            elif choice==2:

                ucompany=input("Enter the Company Name: ").upper()
                ucar_name=input("Enter the Car Name: ").upper()

                mycursor.execute("select * from brands where lower(brand)=lower(%s) and lower(car)=lower(%s)",(ucompany,ucar_name))
                myresult=mycursor.fetchone()

                if myresult:

                    print(50*'-')
                    print("\t Brand and Car Verified!!")
                    print(50*'-')

                    uprice=int(input("Enter the Price: "))
                    uyear=int(input("Enter the Year: "))
                    ufuel_type=input("Enter the fuel type: ")
                    ustock=int(input("Enter the stock: "))

                    xyz="insert into cars(company,car_name,price,year,fuel_type,stock) values (%s,%s,%s,%s,%s,%s)"

                    values=(ucompany,ucar_name,uprice,uyear,ufuel_type,ustock)

                    mycursor.execute(xyz,values)
                    mydb.commit()

                    print("Car Added SUCCESSFULLY")

                else:
                    print("\t Brand or Car Not found")

            #_______________________________________________________________________

            elif choice==3:
                billing()

            #_______________________________________________________________________

            elif choice==4:

                dob=input("Enter the Date of Billing: ")

                mycursor.execute("Select sum(amount) as Sales from billing where date_of_billing=%s",(dob,))
                myresult=mycursor.fetchall()

                if myresult[0][0] is not None:
                    print("Total Sales: ₹",int(myresult[0][0]))
                    print(50*'-')

                else:
                    print("NO ENTRY FOUND")
                    print(50*'-')

            #_______________________________________________________________________

            elif choice==5:

                second_choice=int(input("1)Full Cancel \n 2)Model Change \n 3)Brand_change \n CHOICE:-> "))

                if second_choice==1:

                    confirm=input("You Want to CANCEL the order: \n YES or NO \n").lower()

                    if confirm=='yes':

                        cancel_id=int(input("Enter the Purchase Id: "))
                        ucompany=input("Enter the company name: ").upper()
                        ucar_name=input("Enter the car model name: ").upper()

                        mycursor.execute("update billing set status='cancelled',amount=0,down_payment=0,duration_months=0,rate_of_intrest=0,loan_amount=0,intrest_amount=0,monthly_emi=0 where id=%s",(cancel_id,))
                        mycursor.execute("update cars set stock=stock+1 where company=%s and car_name=%s",(ucompany,ucar_name))

                        mydb.commit()

                        print("ORDER CANCELLED SUCCESSFULLY")

                    else:
                        print("THANK YOU FOR VISITING")

                elif second_choice==2:
                    billing()

                elif second_choice==3:
                    billing()

                else:
                    print("WRONG CHOICE")

            #_______________________________________________________________________

            elif choice==6:
                month=int(input("Enter the Month for the sales: "))

                mycursor.execute(
                    """SELECT company, COUNT(*) 
                    FROM billing 
                    WHERE MONTH(date_of_billing)=%s
                    AND status='okay'
                    GROUP BY company""",
                    (month,)
                )

                myresult=mycursor.fetchall()

                if myresult:
                    for i in myresult:
                        print("Company:",i[0])
                        print("Total Cars Sold:",i[1])
                        print(50*'-')
                else:
                    print("NO SALES FOUND!")

            #_______________________________________________________________________

            elif choice==7:
                date=input("ENTER THE DATE TO CHECK YYYY-MM-DD: ")

                # Models with no 'okay' bill from their purchase date up to the entered date.
                # LIKE lets MARUTI match MARUTI SUZUKI, SCORPIO match SCORPIO N, etc.
                mycursor.execute("""
                    SELECT c.company, c.car_name, c.purchase_date,
                           DATEDIFF(%s, c.purchase_date)
                    FROM cars c
                    WHERE c.purchase_date <= %s
                    AND NOT EXISTS (
                        SELECT 1 FROM billing b
                        WHERE b.status='okay'
                        AND c.company LIKE CONCAT(b.company,'%')
                        AND c.car_name LIKE CONCAT(b.car_name,'%')
                        AND b.date_of_billing BETWEEN c.purchase_date AND %s
                    )
                    ORDER BY c.purchase_date
                """,(date,date,date))

                unsold_cars=mycursor.fetchall()

                if unsold_cars:
                    for i in unsold_cars:
                        print("Company: ",i[0])
                        print("Car: ",i[1])
                        print("Purchase Date: ",i[2])
                        print("Days in stock: ",i[3])
                        print(50*'-')
                else:
                    print("NO UNSOLD MODELS FOUND!")

            #_______________________________________________________________________

            elif choice==8:
                month=int(input("Enter the month: "))

                mycursor.execute("SELECT company,car_name FROM cars")
                all_cars=mycursor.fetchall()

                mycursor.execute("""
                    SELECT company,car_name
                    FROM billing
                    WHERE month(date_of_billing)=%s and status='okay'and year(date_of_billing)=2026
                """,(month,))

                sold_cars=mycursor.fetchall()

                if all_cars:
                    found=False

                    for i in all_cars:
                        if i not in sold_cars:
                            print("Company: ",i[0])
                            print("Car: ",i[1])
                            print(50*'-')
                            found=True

                    if found==False:
                        print("ALL CARS WERE SOLD!")

                else:
                    print("NO CARS FOUND!")

#_______________________________________________________________________



            elif choice==9:
                brand=input("ENTER THE COMPANY: ")
                name=input("ENTER THE CAR MODEL: ")
                stock=int(input("Enter the new stock: "))
                mycursor.execute("Update cars set stock=%s where company=%s and car_name=%s",(stock,brand,name,))
                mydb.commit()
#---------------------------------------------------------------------------------------------------                



            elif choice==10:
                mycursor.execute("SELECT * FROM orders")
                myresult=mycursor.fetchall()

                if myresult:
                    for i in myresult:
                        print("Company: ",i[0])
                        print("Model: ",i[1])
                        print("Stock Left: ",i[2])
                        print("Stock Required: ",i[3])
                        print("Stock Ordered: ",i[4])
                        print(50*'-')

                    second_choice=input(" 1) Approve \n 2) Reject \n INPUT:-> ")

                    if second_choice=="1":
                        stock_ordered=int(input("Enter the Quantity to order: "))

                        mycursor.execute(
                            "UPDATE orders SET stock_ordered=%s WHERE company=%s AND car_name=%s",
                            (stock_ordered,i[0],i[1])
                        )

                        mydb.commit()

                        mycursor.execute(
                            "UPDATE orders SET status=%s WHERE company=%s AND car_name=%s",
                            ('APPROVED',i[0],i[1])
                        )
                        mydb.commit()
                        

                        
                        print("REQUEST APPROVED")

                    elif second_choice=="2":
                        stock_ordered=0

                        mycursor.execute(
                            "UPDATE orders SET stock_ordered=%s WHERE company=%s AND car_name=%s",
                            (stock_ordered,i[0],i[1])
                        )

                        mydb.commit()

                        mycursor.execute(
                            "UPDATE orders SET status=%s WHERE company=%s AND car_name=%s",
                            ('Rejected',i[0],i[1])
                        )
                        

                        print("REQUEST REJECTED")

                    else:
                        print("INVALID CHOICE!")

                else:
                    print("Orders Request EMPTY!!")
                

#-----------------------------------------------------------------------------------------

            elif choice==11:

                print(25*'-',"THANK YOU FOR VISITING",25*'-')
                break

            else:
                print("WRONG CHOICE")

        else:
            print("PASSWORD INNCORRECT")

    #---------------------------------EMPLOYEE SECTION------------------------------------

    elif choice==2:

        print("\n\t Welcome Employee")
        print("Select your choice: ")

        choice=int(input(" 1) View Cars \n 2)Billing \n 3)Cancel Order \n 4)Emergency Stock \n 5)Order_Place \n 6)Request Status \n 7)EXIT \n  Enter your choice:"))

        #____________________________________________________________________________

        if choice==1:

            second_choice=int(input("Select way of searching \n 1)Company name \n 2)Fuel type \n 3)ALL \n Input:->"))

            if second_choice==1:

                ucompany_name=input("Enter the Company Name: ")

                mycursor.execute("select company,car_name,price,year,fuel_type from cars where company=%s order by company ASC",(ucompany_name,))
                myresult=mycursor.fetchall()

                for x in myresult:
                    x=list(x)
                    print(str(x).replace(',','|'))
                    print(50*'-')

            elif second_choice==2:

                ufuel_type=input("Enter the Fuel Type: ")

                mycursor.execute("select company,car_name,price,year,fuel_type from cars where fuel_type=%s order by company ASC",(ufuel_type,))
                myresult=mycursor.fetchall()

                for x in myresult:
                    x=list(x)
                    print(str(x).replace(',','|'))
                    print(50*'-')

            elif second_choice==3:

                mycursor.execute("select company,car_name,price,year,fuel_type from cars order by company ASC")
                myresult=mycursor.fetchall()

                for x in myresult:
                    x=list(x)
                    print(str(x).replace(',','|'))
                    print(50*'-')

            else:
                print("WRONG CHOICE")

        #_____________________________________________________________________________

        elif choice==2:
            billing()

        #_____________________________________________________________________________

        elif choice==3:

            choice=int(input(" 1)Full Cancel \n 2)Model Change \n 3)Brand_change \n CHOICE:-> "))

            if choice==1:

                second_choice=input("You Want to CANCEL the order: \n YES or NO \n").lower()

                if second_choice=='yes':

                    cancel_id=int(input("Enter the Purchase Id: "))
                    ucompany=input("Enter the company name: ").upper()
                    ucar_name=input("Enter the car model name: ").upper()

                    mycursor.execute("update billing set status='cancelled' where id=%s",(cancel_id,))
                    mydb.commit()

                    mycursor.execute("update cars set stock=stock+1 where company=%s and car_name=%s",(ucompany,ucar_name))
                    mydb.commit()

                    print("ORDER CANCELLED SUCCESSFULLY")

                elif second_choice=='no':
                    print(50*'-',"THANKYOU FOR BUYING",50*'-')

            elif choice==2:
                billing()

            elif choice==3:
                billing()

            else:
                print("WRONG CHOICE")
 #_____________________________________________________________________________



        elif choice==4:
            print(25*'-',"EMERGENCY STOCK",25*'-')
            mycursor.execute("select company,car_name,stock from cars where stock<=2")
            myresult=mycursor.fetchall()

            if myresult:
                for i in myresult:
                    print("Company: ",i[0])
                    print("Model: ",i[1])
                    print("Stock: ",i[2])
                          
            else:
                print("\t ALL CARS IN STOCK")

        
        elif choice==5:
            brand=input("ENTER THE COMPANY: ").upper()
            name=input("ENTER THE MODEL: ").upper()

            mycursor.execute(
                "SELECT stock FROM cars WHERE company=%s AND car_name=%s",
                (brand,name)
            )

            myresult=mycursor.fetchone()

            print("STOCK: ",myresult[0])

            if myresult:
                stock_left=myresult[0]

                stock_req=int(input("ENTER THE REQUIRED STOCK: "))

                mycursor.execute(
                    "INSERT INTO orders (company, car_name, stock_left, stock_req) VALUES (%s,%s,%s,%s)",
                    (brand,name,stock_left,stock_req)
                )

                mydb.commit()

                print("ORDER PLACED SUCCESSFULLY!")

            else:
                print("CAR NOT FOUND!")
#---------------------------------------------------------------------------------------------------

        elif choice==6:
            mycursor.execute("select * from orders")
            myresult=mycursor.fetchall()
            print(myresult)
#------------------------------------------------------------------------------------------------


        elif choice==7:

            print(25*'-',"THANK YOU FOR VISITING",25*'-')
            break

        else:
            print("WRONG CHOICE")

    else:
        print("WRONG USER CHOICE")
