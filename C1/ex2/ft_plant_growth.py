# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_growth.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/30 16:43:28 by asuarez           #+#    #+#              #
#    Updated: 2026/11/30 17:10:49 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'to simulate growth i will have days and growth'
'returns on methds for asignation'

class Plant:
	name = str
	height = int
	ageday = int

	def grow(self, week):
		self.height = 20 + week * 0.1
		return self.height

	def age(self):
		self.ageday += 1
		

Acorn = Plant()
Acorn.name = "Acorn"
Acorn.height = 20
Acorn.ageday = 3
for i in range(8):
	print(f"=== Day {i} ===")
	print(f"{Acorn.name}: {Acorn.height}, {Acorn.ageday} days old")
	Acorn.grow(i)
	Acorn.age()
x = Acorn.grow(7)
x -= Acorn.grow(1)
print(f"Growth this week: {x}")
