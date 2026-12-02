# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_raise_exception.py                              :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/01 21:24:54 by asuarez           #+#    #+#              #
#    Updated: 2026/12/02 19:05:24 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'int(), print()'
'as makes na alias as'
'print(f"{}") prints the fstring  '
' also print("",e)'

def input_temperature(temp_str):
	try:
		a = int(temp_str)
		if 0 <= a <= 40
			print("temp",a)
			return a
		else:
			raise ValueError("Bad temp")
	except ValueError:
		raise ValueError("Data no a temp")

def extrem_temp(temp_str):
	try:
		a = int(temp_str)
		if -50 <= a <= 100
			print(f"temp : {a}")
			return a
		raise ValueError("Temperature not good")
	except ValueError("Data bad"):
		return None

def test_temperature():
	
	print(input_temperature("25"))
	try:
		input_temperature("50")
	except ValueError:
		print("over temp 0 40 ")
	try:
		extrem_temp(200)
	except ValueError:
		print("extrem temp -50 100")
	
	

if (__name__ == "__main__"):
	test_temperature()