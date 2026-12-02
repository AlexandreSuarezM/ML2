# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_different_errors.py                             :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/02 19:02:25 by asuarez           #+#    #+#              #
#    Updated: 2026/12/02 19:40:03 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'diferent tipe of error'
'value one makes it if the value is not intended'
'ej passin a str instead on an int'
'Other errors could be TypeErr if they mismatch the tipe so a obs for an int'
'''
except ValueError as e:
    print("Error:", e)
    print("Error type:", type(e))
    print("Error name:", type(e).__name__)
'''
'Subject as target : creates alias of the subjest as the target'
'rause raises error of tipe following tipe the string just is a message to return from it optional'

def garden_operations(operation_number):
	if operation_number == 0:
		raise ValueError("Value Error")
	elif operation_number == 1:
		raise ZeroDivisionError("Zero division")
	elif  operation_number == 2:
		raise FileNotFoundError("File not found")
	elif operation_number == 3:
		raise TypeError("Mismaching arguments")
	else:
		print("No error")
		return None
		
def test_error_types():
	for i in [0,1,2,3,4]:
		try:
			garden_operations(i)
		except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
			print(f"{e}")

	print("Hold")

if __name__ == "__main__":
	test_error_types()
	
