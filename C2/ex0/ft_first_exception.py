# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_first_exception.py                              :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/01 19:36:19 by asuarez           #+#    #+#              #
#    Updated: 2026/12/02 19:10:39 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #


'Authorized: int(), print()'
'ValueError is ifthe vale is worng no the type'
'a str can be accepted has int'
'a function accepting the type raises a value error or works'
' a missing argument raises a type error'
'to check the error  print(type(e).__name__)'
'as e aliases previoues to tthe as target'
'print("", e ) arguments '
'try and except catch the error but dont kill the program'
'print(type(e)) also shows the error'
'raise generates exception'
'exception raised python looks for a handler'
'the propagation of an exception can terminate the program'
'eitherway dont use raise and dont use try except in test'
'I eave it because it was crucial for understanding '

def input_temperature(temp_str):
	try:
		a = int(temp_str)
		return a
	except ValueError("Value not supported"):
		raise ValueError("Value not supported")

def test_temperature():

	print(input_temperature("25"))
	try:
		input_temperature("ab")
	except ValueError as e:
		print("Error:", e)
		
	print(input_temperature(None))
	
if (__name__ == "main"):
	test_temperature()
	