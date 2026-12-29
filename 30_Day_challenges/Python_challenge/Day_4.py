#day 4. tip calculator. ask for the bill and print what a 20% tip is, so `50` gives you `10`.

#step 1 build the input variable to contain the bill
bill = float(input('How Much is your Bill?: $'))
# Step 2 create the variable to how the tip mount
tip_total = bill * 0.20
# Step 3 print the tip total to the terminal as with the decimal place
# added a f-string message for funzies
print(f'Your tip out will be ${tip_total:.2f}, Your server thanks you!')