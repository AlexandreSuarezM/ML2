# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_security.py                              :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/30 17:19:40 by asuarez           #+#    #+#              #
#    Updated: 2026/12/01 18:53:45 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'using init as a generation'
'_ underscore notation to make variables in teamgroup'
class Plant():
	def __init__(self, name, height, age):
		self._name = name
		self._height = height
		self._age = age
		if(height < 0):
			self._height = 0
	def set_height(self, height):
		if (height < 0): 
			print("height cant be negative you fool")
			return FALSE
		self._height = height
			return TRUE
			
	def get_height(self, age):
		if (height < 0):
			print("height cant be negative you fool")
			return False
		print(f"hight: {self._height}")
			return True
	def set_age(self, age):
		if(age < 0):
			print("Plant has to go past the seeding")
			return False
		self._age = age
	def get_age(self, age)
		if (age < 0):
			print("Unseeded plant")
			return False
		print(f"age:{self._age}")


if (__name__ == "__main__")
	print("=== Garden Security System ===")
	M = Plant("mhalkita",2, 3)
	print(f"Plant :{M.__name__}: {M._height}cm : age {M,_age}")
	M.set_height(30)
	print(f"updated height {M._height}")
	M.set_age(18)
	print(f"updated age {M._age}")
	M.set_age(-5)
	M.set_height(-5)
	