# This block of code sets the account number and makes the program true
import random
account_number = random.randint(1000, 9000)
program_in_progress = True

while program_in_progress:  # code is inside a loop so it can be terminated early when necessary
   cust_name = input("Enter your name.\n").strip()
   cust_address = input("Enter your address.\n").strip()
   cust_phone = input("Enter your phone number.\n").strip() # name, address, & phone will take any input

   # v METER INPUTS + VALIDITY CHECKS v
   invalid_code = True
   invalid_beg = True
   invalid_end = True
   # verification one-by-one, each will repeat until they have valid inputs
   while invalid_code:
       cust_code = input("Enter customer code (R for Residential, C for Commercial, I for Industrial):\n").upper().strip()
       if not (len(cust_code) != 1 or cust_code not in {"R", "C", "I"}):
           invalid_code = False
       else:
           print(f"Invalid input {cust_code}")
   while invalid_beg: # gets beginning reading; stays invalid until intended input
       cust_beg_meter = input("Enter beginning reading (between 0 and 999999999)\n")
       if not cust_beg_meter.isdigit(): # non-digit character filter; if not a digit, then invalid
           print(f"Invalid input {cust_beg_meter}")
           continue
       else:
           cust_beg_meter = int(cust_beg_meter)
       if not (cust_beg_meter > 999999999 or cust_beg_meter < 0):  # checks range of meter rating
           invalid_beg = False
       else:
           print(f"Invalid input {cust_beg_meter}")
   while invalid_end: # gets end reading; stays invalid until intended input
       cust_end_meter = input("Enter ending reading (between 0 and 999999999)\n")
       if not cust_end_meter.isdigit(): # non-digit character filter, if not a digit, then invalid
           print(f"Invalid input {cust_end_meter}")
           continue
       else:
           cust_end_meter = int(cust_end_meter)
       if not (cust_end_meter > 999999999 or cust_end_meter < 0):  # checks range of meter rating
           invalid_end = False
       else:
           print(f"Invalid input {cust_end_meter}")

    # -----------------------------------------------------------------------------------------

    # v GALLON CALCULATION v
   used_gallons = (cust_end_meter - cust_beg_meter) / 10
   # calculates the total gallons used by the customer, then translates gallon amount to tenths
   if (cust_end_meter < cust_beg_meter) or (cust_beg_meter + cust_end_meter > 999999999):
       used_gallons = ((cust_end_meter - cust_beg_meter) % 1000000000) / 10
       # accounts for if the end meter is less than the beginning; assumes the amount exceeds max digits and meter loops back

    # -----------------------------------------------------------------------------------------

   # v BILL CALCULATION v
   if cust_code == "R":
       amount_billed = 5.0 + (0.0005 * used_gallons)
   elif cust_code == "C":
       amount_billed = 1000.00
       if used_gallons > 4000000:
           amount_billed += ((used_gallons - 4000000) * 0.00025)
   elif cust_code == "I":
       amount_billed = 1000.00
       if 4000000 < used_gallons <= 10000000:
           amount_billed = 2000.00
       elif used_gallons >= 10000000:
           amount_billed = 2000.00 + ((used_gallons - 10000000) * 0.00025)

    # -----------------------------------------------------------------------------------------

   # v FINAL OUTPUT v
   print(f"\nWATER UTILITIES | BILL REPORT\nACCOUNT NUMBER: {account_number}")
   print(f"------------------------------------")
   print(f"Customer Name: {cust_name}\nPhone Number: {cust_phone}\n")
   if cust_code == "R":
       print(f"Customer Code: {cust_code} - (Residential)")
   elif cust_code == "C":
       print(f"Customer Code: {cust_code} - (Commercial)")
   elif cust_code == "I":
       print(f"Customer Code: {cust_code} - (Industrial)")
   print(f"Customer Address: {cust_address}")
   print(f"------------------------------------")
   print("Beginning Meter Rating {:0>9}".format(cust_beg_meter))
   print("Ending Meter Rating {:0>9}".format(cust_end_meter))
   print(f"Gallon Consumption: {used_gallons}")
   print(f"------------------------------------")
   print(f"\t  | Total Bill: ${float(amount_billed):.2f} |\n")
   account_number += 1


   if input("New Calculation? (Y/N):\n").upper().strip() == "N": # repeats all logic if Y, stops program loop if N
       program_in_progress = False