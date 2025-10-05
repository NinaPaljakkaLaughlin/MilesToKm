#we receive an input in miles as a float
#we reeive a conversion of those miles to km as a float
#we have a function that prints the result of the conversion

#write a main program which calls the function get_distance_in_miles() and stores
#the value it reutrns to a variable

miles = get_distance_in_miles()

#then pass the variable as a parameter to the function convert_to_kilometers(miles)
#store the result in another variable

kms = convert_to_kilometers(miles)

#pass the two variables to the function display_conversion(miles, kms) to display

display_conversion(miles, kms)
