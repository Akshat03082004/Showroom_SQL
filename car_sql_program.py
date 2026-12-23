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
        purchase_id=int(input("Enter the Purchase ID: "))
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

            intrest_amount=loan_amount*rate_of_intrest*duration_months/(100*12)

            monthly_emi=(loan_amount+intrest_amount)/duration_months

            amount=down_payment+loan_amount+intrest_amount

        #________________________ BILL PRINTING ________________________

        print("\n")
        print(60*"-")
        print("\t\t CAR SHOWROOM BILL")
        print(60*"-")

        print("Purchase ID: ",purchase_id)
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

        choice=input("FINALIZE BILL: \n YES or NO \n INPUT:->")
        if choice=='yes':
            abc="""insert into billing
            (id,buyer_name,company,car_name,payment_mode,date_of_billing,amount,
            down_payment,duration_months,rate_of_intrest,loan_amount,intrest_amount,monthly_emi)
            values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

            values=(purchase_id,buyer,ucompany,ucar_name,payment_mode,dob,amount,
                    down_payment,duration_months,rate_of_intrest,loan_amount,
                    intrest_amount,monthly_emi)

            mycursor.execute(abc,values)
            mydb.commit()

            mycursor.execute(
                "UPDATE cars SET stock=stock-1 WHERE company=%s AND car_name=%s",
                (ucompany,ucar_name)
            )

            mydb.commit()

            print("Billing Successfully Saved!")
        else:
            print(25*'-','THANKYOU FOR VISITING',25*'-')
    else:
        print("\t\tSorry We dont have this Car Available")




while True:
    print("--------------------------WELCOME TO THE SHOWROOM-----------------------")
    choice=int(input("SELECT USER: \n 1)Admin \n 2)Empployee \n Input:-> "))
#___________________________________ADMIN SECTION_____________________________________
    if choice==1:
        password=input("ENTER THE PASSWORD: ")
        if password=='admin':
            print(50*'-')
            print("\t\t Welcome BOSS ")
            print(50*'-')
            print("Select your choice: ")
            choice=int(input(" 1) View Cars \n 2)Add Car \n 3)Billing \n 4)View Accounts \n 5)EXIT \n Enter your choice:"))
#_______________________________________________________________________________________
            if choice==1:
                choice=int(input("Select way of searching \n 1)Company name \n 2)Fuel type \n 3)ALL"))
                if choice==1:
                    ucompany_name=input("Enter the Company Name: ")
                    mycursor.execute("select * from cars where company=%s order by company ASC",(ucompany_name,))
                    myresult=mycursor.fetchall()

                    for x in myresult:
                        x=list(x)
                        print(str(x).replace(',','|'))
                        print(50*'-')

                if choice==2:
                    ufuel_type=input("Enter the Fuel Type: ")
                    mycursor.execute("select * from cars where fuel_type=%s order by company ASC",(ufuel_type,))
                    myresult=mycursor.fetchall()

                    for x in myresult:
                        x=list(x)
                        print(str(x).replace(',','|'))
                        print(50*'-')

                if choice==3:
                    mycursor.execute("select * from cars order by company ASC")
                    myresult=mycursor.fetchall()

                    for x in myresult:
                        x=list(x)
                        print(str(x).replace(',','|'))
                        print(50*'-')
#______________________________________________________________________________________

            if choice==2:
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

#__________________________________________________________________________________________________________



            if choice==3:
                billing()

#_________________________________________________________________________________________
            if choice==4:
                dob=input("Enter the Date of Billing: ")
                mycursor.execute("Select sum(amount) as Sales from billing where date_of_billing=%s",(dob,))
                myresult=mycursor.fetchall()

                for x in myresult:
                    print("Total Sales: ₹",int(x[0]))
                    print(50*'-')
#___________________________________________________________________________________________________________                
            if choice==5:
                print(25*'-',"THANK YOU FOR VISITING",25*'-')
                break

        else:
            print("PASSWORD INNCORRECT")








#---------------------------------EMPLOYEE SECTION------------------------------------
    if choice==2:
        print("\n\t Welcome Employee")
        print("Select your choice: ")
        choice=int(input(" 1) View Cars \n 2)Billing \n 3)EXIT \n Enter your choice:"))
        #____________________________________________________________________________
        if choice==1:
            choice=int(input("Select way of searching \n 1)Company name \n 2)Fuel type \n 3)ALL \n Input:->"))
            if choice==1:
                ucompany_name=input("Enter the Company Name: ")
                mycursor.execute("select company,car_name,price,year,fuel_type from cars where company=%s order by company ASC",(ucompany_name,))
                myresult=mycursor.fetchall()

                for x in myresult:
                    x=list(x)
                    print(str(x).replace(',','|'))
                    print(50*'-')

            if choice==2:
                ufuel_type=input("Enter the Fuel Type: ")
                mycursor.execute("select company,car_name,price,year,fuel_type from cars where fuel_type=%s order by company ASC",(ufuel_type,))
                myresult=mycursor.fetchall()

                for x in myresult:
                    x=list(x)
                    print(str(x).replace(',','|'))
                    print(50*'-')

            if choice==3:
                mycursor.execute("select company,car_name,price,year,fuel_type from cars order by company ASC")
                myresult=mycursor.fetchall()

                for x in myresult:
                    x=list(x)
                    print(str(x).replace(',','|'))
                    print(50*'-')

                

                
        #_____________________________________________________________________________

        if choice==2:
            purchase_id=int(input("Enter the Purchase ID: "))
            buyer=input("Enter the Buyer's Name: ")
            ucompany=input("Enter the Company Name: ")
            ucar_name=input("Enter the Car Name: ")
            payment=input("Enter the Mode of Payment: ")
            dob=input("Enter the Date of Billing: ")
            amount=int(input("Enter the Amount: "))

            abc="insert into billing(id,buyer_name,company,car_name,payment_mode,date_of_billing,amount) values (%s,%s,%s,%s,%s,%s,%s)"

            values=(purchase_id,buyer,ucompany,ucar_name,payment,dob,amount)

            mycursor.execute(abc,values)

            mydb.commit()

            mycursor.execute("update cars set stock=stock-1 where car_name=%s",(ucar_name,))

            mydb.commit()

        #_________________________________________________________________________________________

            
        if choice==3:
            print(25*'-',"THANK YOU FOR VISITING",25*'-')
            break





















                


