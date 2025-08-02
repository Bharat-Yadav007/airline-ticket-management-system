# Source Code: -

try:
    print ("")
    print ("                --------------------------------------------------------                ")
    print ("                ||WELCOME TO BHARAT AIRLINES TICKET MANAGEMENT SYSTEM ||                ")
    print ("                --------------------------------------------------------                ")
    print ("")

    import mysql.connector

    # Creating the database if it doesn't exists on the host computer
    cn = mysql.connector.connect(host="localhost",user="root",password="root")
    cursor = cn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS airlinesdataset")
    cn.commit()
    cursor.close()
    cn.close()

    # Connecting to the database
    cn = mysql.connector.connect(host="localhost",
                                 user="root",
                                 password="root",
                                 database="airlinesdataset")
    cursor = cn.cursor()

    # Creating the tables if it doesn't exists on the host computer
    def crt_tbl():
        crt_tbl_users = ('''
                         CREATE TABLE IF NOT EXISTS users(
                         user_id INT PRIMARY KEY AUTO_INCREMENT,
                         name VARCHAR(255),
                         phone_number INT UNIQUE,
                         email VARCHAR(255) UNIQUE NOT NULL,
                         password VARCHAR(255) NOT NULL,
                         address VARCHAR(255),
                         passport_number VARCHAR(255))
                         ''')
        crt_tbl_flights = ('''
                             CREATE TABLE IF NOT EXISTS flights(
                             flight_id INT PRIMARY KEY AUTO_INCREMENT,
                             origin_airport VARCHAR(255) NOT NULL,
                             destination_airport VARCHAR(255) NOT NULL,
                             departure_date DATE NOT NULL,
                             arrival_date DATE NOT NULL,
                             airline VARCHAR(255) NOT NULL,
                             airplane_model VARCHAR(255) NOT NULL,
                             price INT NOT NULL,
                             available_seats INT NOT NULL)
                             ''')
        crt_tbl_tickets = ('''
                           CREATE TABLE IF NOT EXISTS tickets(
                           ticket_id INT PRIMARY KEY AUTO_INCREMENT,
                           user_id INT,
                           FOREIGN KEY(user_id) REFERENCES users(user_id),
                           flight_id INT,
                           FOREIGN KEY(flight_id) REFERENCES flights(flight_id))
                           ''')
        cursor.execute(crt_tbl_users)
        cursor.execute(crt_tbl_flights)
        cursor.execute(crt_tbl_tickets)
        cn.commit()

    # Function to display a user's info
    def display_user():
        global email
        if email == "admin":
            email = input("Enter user email: ")
            password = input("Enter user password: ")
        else:
            password = input("Enter the password again: ")
        sql = ('''SELECT user_id,name,phone_number,email,address,passport_number 
               FROM users WHERE email = %s AND password = %s ''')
        cursor.execute(sql,(email,password))
        user_details_display = cursor.fetchall()
        for user in user_details_display:
            print(f"User ID: {user[0]}")
            print(f"Name: {user[1]}")
            print(f"Phone Number: {user[2]}")
            print(f"Email: {user[3]}")
            print(f"Address: {user[4]}")
            print(f"Passport Number: {user[5]}")
            print("----------------------------------------------")

    # Function to display all user's info
    def display_all_users():
        sql = ("SELECT user_id,name,phone_number,email,address,passport_number FROM users ")
        cursor.execute(sql)   
        all_user_details = cursor.fetchall()
        print("The Customer details are as follows:- ")
        print("")
        for user in all_user_details:
            print(f"User ID: {user[0]}")
            print(f"Name: {user[1]}")
            print(f"Phone Number: {user[2]}")
            print(f"Email: {user[3]}")
            print(f"Address: {user[4]}")
            print(f"Passport Number: {user[5]}")
            print("----------------------------------------------")

    # Function to enter new user
    def register_user():
        name = input("Enter your name: ")
        phone_number = int(input("Enter your phone number: "))
        email = input("Enter email address: ")
        password = input("Enter password: ")
        address = input("Enter your address: ")
        passport_number = input("Enter passport number: ")
        register_user_details = (name,phone_number,email,password,address,passport_number)
        register_user = ('''
                         INSERT INTO users(
                         name,
                         phone_number,
                         email,
                         password,
                         address,
                         passport_number) 
                         VALUES(%s,%s,%s,%s,%s,%s)
                         ''')
        cursor.execute(register_user,register_user_details)
        cn.commit()
        # Confirming that the user has been registered
        show_user_id = ('''
                        SELECT user_id FROM users 
                        WHERE name = %s AND 
                        phone_number = %s 
                        AND email = %s 
                        AND password = %s 
                        AND address = %s 
                        AND passport_number = %s
                        ''')
        cursor.execute(show_user_id,register_user_details)
        user_id = cursor.fetchone()
        for user in user_id:
            print("Your user ID is:",user)
            print("User registered successfully!")

    # Function to edit user data
    def edit_user():
        user_id = int(input("Enter original user Id: "))
        name = input("Enter your name: ")
        phone_number = int(input("Enter your phone number: "))
        email = input("Enter email address: ")
        password = input("Enter password: ")
        address = input("Enter your address: ")
        passport_number = input("Enter passport number: ")
        edit_user_details = (name,
                             phone_number,
                             email,
                             password,
                             address,
                             passport_number,
                             user_id)
        edit_user = ('''
                     UPDATE users SET 
                     name = %s,
                     phone_number = %s,
                     email = %s,
                     password = %s,
                     address = %s,
                     passport_number = %s 
                     WHERE user_id = %s 
                     ''')
        cursor.execute(edit_user,edit_user_details)
        cn.commit()
        print("User",user_id,"edited successfully!")

    # Function to delete user data
    def delete_user():
        user_id = int(input("Enter original user Id: "))
        delete_user = ("DELETE FROM users where user_id = %s ")
        cursor.execute(delete_user,(user_id,))
        cn.commit()
        print("User",user_id,"deleted successfully!")

    # Function to view all flights
    def view_all_flights():
        cursor.execute("SELECT * FROM Flights")
        flights = cursor.fetchall()
        for flight in flights:
            print(f"Flight ID: {flight[0]}")
            print(f"Origin: {flight[1]}")
            print(f"Destination: {flight[2]}")
            print(f"Departure Date: {flight[3]}")
            print(f"Arrival Date: {flight[4]}")
            print(f"Airline: {flight[5]}")
            print(f"Airplane Model: {flight[6]}")
            print(f"Price: Rs.{flight[7]}")
            print(f"Available Seats: {flight[8]}")
            print("----------------------------------------------")

    # Function to view available flights with search functionality
    def view_available_flights():
        origin = input("Enter origin airport (optional): ")
        destination = input("Enter destination airport (optional): ")
        date = input("Enter flight's departure date (YYYY-MM-DD) (optional): ")
        price = input("Sort by price range?  y/n (optional): ")
        if price.lower() == "y":
            starting_price = input("Enter the starting price: ")
            ending_price = input("Enter the ending price: ")
        
        query = ("SELECT * FROM Flights WHERE available_seats > 0")
        if origin:
            query += f" AND origin_airport='{origin}'"
        if destination:
            query += f" AND destination_airport='{destination}'"
        if date:
            query += f" AND departure_date='{date}'"
        if price.lower() == "y":
            query += f" AND price BETWEEN '{starting_price}' AND '{ending_price}'"
        cursor.execute(query)
        flights = cursor.fetchall()

        if flights:
            print("")
            print("Available Flights:- ")
            for flight in flights:
                print(f"Flight ID: {flight[0]}")
                print(f"Origin: {flight[1]}")
                print(f"Destination: {flight[2]}")
                print(f"Departure Date: {flight[3]}")
                print(f"Arrival Date: {flight[4]}")
                print(f"Airline: {flight[5]}")
                print(f"Airplane Model: {flight[6]}")
                print(f"Price: Rs.{flight[7]}")
                print(f"Available Seats: {flight[8]}")
                print("----------------------------------------------")
        else:
            print("No flights available for the given criteria.")

    # Function to enter new flight
    def register_flight():
        origin_airport = input("Enter the origin: ")
        destination_airport = input("Enter the destination: ")
        departure_date = input("Enter the date of departure(in YYYY-MM-DD): ")
        arrival_date = input("Enter the date of arrival(in YYYY-MM-DD): ")
        airline = input("Enter the airline: ")
        airplane_model = input("Enter the airplane model: ")
        price = int(input("Enter the price: "))
        available_seats = int(input("Enter the number of available seats: "))
        register_flight_details = (origin_airport,
                                   destination_airport,
                                   departure_date,
                                   arrival_date,
                                   airline,
                                   airplane_model,
                                   price,
                                   available_seats)
        register_flight = ('''
                           INSERT INTO flights(
                           origin_airport,
                           destination_airport,
                           departure_date,
                           arrival_date,
                           airline,
                           airplane_model,
                           price,
                           available_seats) 
                           VALUES(%s,%s,%s,%s,%s,%s,%s,%s)
                           ''')
        cursor.execute(register_flight,register_flight_details)
        cn.commit()
        # Confirming that the flight has been registered
        show_flight_id = ('''
                          SELECT flight_id FROM flights 
                          WHERE origin_airport = %s 
                          AND destination_airport = %s 
                          AND departure_date = %s 
                          AND arrival_date = %s 
                          AND airline = %s 
                          AND airplane_model = %s 
                          AND price = %s 
                          AND available_seats = %s
                          ''')
        cursor.execute(show_flight_id,register_flight_details)
        flight_id_list = cursor.fetchall()
        for flight_id in flight_id_list:
            for flight in flight_id:
                print("Flight ID is:",flight)
                print("Flight registered successfully!")

    # Function to edit flight data
    def edit_flight():
        flight_id = int(input("Enter original flight Id: "))
        origin_airport = input("Enter the origin: ")
        destination_airport = input("Enter the destination: ")
        departure_date = input("Enter the date of departure(in YYYY-MM-DD): ")
        arrival_date = input("Enter the date of arrival(in YYYY-MM-DD): ")
        airline = input("Enter the airline: ")
        airplane_model = input("Enter the airplane model: ")
        price = int(input("Enter the price: "))
        available_seats = int(input("Enter the number of available seats: "))
        edit_flight_details = (origin_airport,
                               destination_airport,
                               departure_date,
                               arrival_date,
                               airline,
                               airplane_model,
                               price,
                               available_seats,
                               flight_id)
        edit_flight = ('''
                       UPDATE flights SET 
                       origin_airport = %s,
                       destination_airport = %s,
                       departure_date = %s,
                       arrival_date = %s,
                       airline = %s,
                       airplane_model = %s,
                       price = %s,
                       available_seats = %s 
                       WHERE flight_id = %s 
                       ''')
        cursor.execute(edit_flight,edit_flight_details)
        cn.commit()
        print("Flight",flight_id,"edited successfully!")

    # Function to delete flight data
    def delete_flight():
        flight_id = int(input("Enter original flight Id: "))
        delete_flight = ("DELETE FROM flights WHERE flight_id = %s ")
        cursor.execute(delete_flight,(flight_id,))
        cn.commit()
        print("Flight",flight_id,"deleted successfully!")

    # Function to display all ticket info
    def display_all_tickets():
        sql = ("SELECT * FROM tickets")
        cursor.execute(sql)   
        all_ticket_details = cursor.fetchall()
        print("The Tickets are as follows : ")
        for ticket in all_ticket_details:
            print(f"Ticket ID: {ticket[0]}")
            print(f"User ID: {ticket[1]}")
            print(f"Flight ID: {ticket[2]}")
            print("----------------------------------------------")

    # Function to display a ticket info
    def display_ticket():
        ticket_id = int(input("Enter your Ticket ID: "))
        sql = ("SELECT * FROM tickets WHERE ticket_id = %s ")
        cursor.execute(sql,(ticket_id,))
        ticket_details_display = cursor.fetchall()
        for ticket in ticket_details_display:
            print(f"Ticket ID: {ticket[0]}")
            print(f"User ID: {ticket[1]}")
            print(f"Flight ID: {ticket[2]}")
            print("----------------------------------------------")

    # Function to book a ticket
    def book_ticket():
        user_id = int(input("Enter your user Id: "))
        flight_id = int(input("Enter flight Id: "))
        cursor.execute("SELECT available_seats FROM flights WHERE flight_id = %s", (flight_id,))
        available_seats_list = cursor.fetchone()
        for available_seats in available_seats_list:
            if available_seats > 0:
                # Update flight availability
                cursor.execute('''
                               UPDATE flights 
                               SET available_seats = available_seats-1 
                               WHERE flight_id = %s''', 
                               (flight_id,))
                cursor.execute('''
                               INSERT INTO tickets (flight_id, user_id) 
                               VALUES (%s, %s)''', 
                               (flight_id, user_id))
                cn.commit()
                # Confirming that the ticket has been booked
                cursor.execute("SELECT ticket_id FROM tickets WHERE user_id = %s",(user_id,))
                ticket_id = cursor.fetchone()
                for ticket in ticket_id:
                    print("Your ticket ID is:",ticket)
                    print("Ticket booked successfully!")
            else:
                print("Sorry, that flight is fully booked.")

    # Function to edit ticket
    def edit_ticket():
        previous_ticket_id = int(input("Enter previous ticket Id: "))
        user_id = int(input("Enter your user Id: "))
        previous_flight_id = int(input("Enter previous flight Id: "))
        new_flight_id = int(input("Enter new flight Id: "))
        # Deleting previous flight
        cursor.execute("SELECT * FROM tickets WHERE ticket_id = %s", (previous_ticket_id,))
        ticket = cursor.fetchone()
        if ticket:
            flight_id = ticket[2]
            user_id = ticket[1]
            cursor.execute("DELETE FROM Tickets WHERE ticket_id = %s", (previous_ticket_id,))
            # Update flight availability
            cursor.execute('''UPDATE flights 
                           SET available_seats = available_seats+1 
                           WHERE flight_id = %s''', 
                           (previous_flight_id,))
            cn.commit()
            print("Ticket",ticket_id,"canceled successfully!")
        else:
            print("Invalid ticket ID.")
        # Booking new flight
        cursor.execute("SELECT available_seats FROM flights WHERE flight_id = %s", (new_flight_id,))
        available_seats = cursor.fetchone()
        if available_seats > 0:
            # Update flight availability
            cursor.execute('''UPDATE flights 
                           SET available_seats = available_seats-1 
                           WHERE flight_id = %s''', 
                           (new_flight_id,))
            cursor.execute('''INSERT INTO tickets (
                           flight_id, user_id) 
                           VALUES (%s, %s)''', 
                           (new_flight_id, user_id))
            cn.commit()
            # Confirming that the ticket has been booked
            cursor.execute("SELECT FROM tickets WHERE user_id = %s",(user_id,))
            ticket_id = cursor.fetchone()
            for ticket in ticket_id:
                print("Your new ticket ID is:",ticket)
                print("New ticket booked successfully!")
        else:
            print("Sorry, that flight is fully booked.")

    # Function to cancel a ticket
    def cancel_ticket():
        ticket_id = int(input("Enter Ticket ID which is to be cancled: "))
        cursor.execute("SELECT * FROM Tickets WHERE ticket_id = %s", (ticket_id,))
        ticket = cursor.fetchone()
        if ticket:
            flight_id = ticket[2]
            user_id = ticket[1]
            cursor.execute("DELETE FROM tickets WHERE ticket_id = %s", (ticket_id,))
            # Update flight availability
            cursor.execute('''UPDATE flights 
                           SET available_seats = available_seats+1 
                           WHERE flight_id = %s''', 
                           (flight_id,))
            cn.commit()
            print("Previous ticket",ticket_id,"canceled successfully!")
        else:
            print("Invalid ticket ID.")

    # Closeing database connection
    def close():
        cursor.close()
        cn.close()
        print("Exited.")

    # Airlines Menu
    def Airlines_Menuset():
        while True:
            print("")
            print("Menu: ")
            print("Enter 1: To view a user details.")
            print("Enter 2: To view all user details.")
            print("Enter 3: To enter new user data.")
            print("Enter 4: To edit user data.")
            print("Enter 5: To delete user data.")
            print("Enter 6: To view all flight data.")
            print("Enter 7: To view available flight data.")
            print("Enter 8: To enter flight data.")
            print("Enter 9: To edit flight data.")
            print("Enter 10: To delete flight data.")
            print("Enter 11: To view all tickets.")
            print("Enter 12: To view a ticket.")
            print("Enter 13: To book a ticket.")
            print("Enter 14: To edit a ticket.")
            print("Enter 15: To cancel a ticket.")
            print("Enter 16: Exit.")
            print("")
        
            userinput = int(input("Enter your choice: "))
            if userinput == 1:
                display_user()
            elif userinput == 2:
                display_all_users()
            elif userinput == 3:
                register_user()
            elif userinput == 4:
                edit_user()
            elif userinput == 5:
                delete_user()
            elif userinput == 6:
                view_all_flights()
            elif userinput == 7:
                view_available_flights()
            elif userinput == 8:
                register_flight()
            elif userinput == 9:
                edit_flight()
            elif userinput == 10:
                delete_flight()
            elif userinput == 11:
                display_all_tickets()
            elif userinput == 12:
                display_ticket()
            elif userinput == 13:
                book_ticket()
            elif userinput == 14:
                edit_ticket()
            elif userinput == 15:
                cancel_ticket()
            elif userinput == 16:
                close()
                break
            else:
                print("Invalid choice, please enter correct choice")

    # Consumer Menu
    def Consumer_Menuset():
        while True:
            print("")
            print("Menu: ")
            print("Enter 1: To view user details.")
            print("Enter 2: To edit user data.")
            print("Enter 3: To delete user data.")
            print("Enter 4: To view available flight data.")
            print("Enter 5: To view a ticket.")
            print("Enter 6: To book a ticket.")
            print("Enter 7: To edit a ticket.")
            print("Enter 8: To cancel a ticket.")
            print("Enter 9: Exit.")
            print("For help contact us on 9999999999.")
            print("")
        
            userinput=int(input("Enter your choice: "))
            if userinput == 1:
                display_user()
            elif userinput == 2:
                edit_user()
            elif userinput == 3:
                delete_user()
            elif userinput == 4:
                view_available_flights()
            elif userinput == 5:
                display_ticket()
            elif userinput == 6:
                book_ticket()
            elif userinput == 7:
                edit_ticket()
            elif userinput == 8:
                cancel_ticket()
            elif userinput == 9:
                close()
                break
            else:
                print("Invalid choice, please enter correct choice")

    # User login function
    def login():
        global email
        email = input("Enter your email address: ")
        global password
        password = input("Enter your password: ")

    def Menu():
        if email == "admin":
            if password == "admin":
                Airlines_Menuset()
            else:
                print("Incorrect Password")
                print('''In case you have forgot your password, please contact 
                      Bharat Yadav (creator of this code)''')
        else:
            email_check()

    def email_check():
        cursor.execute("SELECT email FROM users WHERE email = %s",(email,))
        user_email = cursor.fetchone()
        if user_email == None:
            print("This email doesn't exist")
            reg_email = input("Do you want to register as a new user? y/n : ")
            if reg_email.lower() == "y":
                print("")
                register_user()
            else:
                close()
        else:
            for i in user_email:
                if i == email:
                    password_check()
                else:
                    print("This email doesn't exist")
                    reg_email = input("Do you want to register as a new user? y/n : ")
                    if reg_email.lower() == "y":
                        print("")
                        register_user()
                    else:
                        close()
                        break

    def password_check():
        cursor.execute("SELECT password FROM users WHERE email = %s",(email,))
        user_password = cursor.fetchone()
        for i in user_password:
            if i == password:
                print("Login Successful!")
                Consumer_Menuset()
            else:
                print("Incorrect Password, please enter correct password.")
                print('''In case you have forgot your password, 
                      please contact the airlines on bharatairlines@xyz.com''')
                close()
                break

    crt_tbl()
    while True:
        login()
        Menu()
        break
except:
    print("404: An error occured")
    print(":/")