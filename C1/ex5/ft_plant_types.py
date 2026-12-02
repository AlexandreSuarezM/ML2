# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_types.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/01 18:54:15 by asuarez           #+#    #+#              #
#    Updated: 2026/12/01 19:46:43 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'super(), print(), range(), round()'
'subchalesses inherits so Flower has acces to palnt '
'create class create class Flowr(Plant)'
'now inheritance comes via Flower(Plant)'
'a method in the children overides the method in the father '
' accesing father on child via  super()'
' remember no to share method with variable otherwhise in th call its  condusing '
class Plat():
	def __init__(self, name, height, age)
		self.name = name
		self.height = height
		self.age_day = age
	def show(self):
		print(f"{self.name}: {self.height}cm, {self.age} days old")
	def grow(self, week):
		self.height = 20 + week * 0.1
		return self.height

	def age(self):
		self.ageday += 1
class Flower(Plant):
	def __init__(self, name, height, age, bloom)
		super().__init__(self, name, height, age)
		self.bloom = bloom
	def override(self)
		super().show()
		if(self.bloom != 0):
			print(f"plant has bloomed")
		else:
			print(f"plant is yet to bloom")
class Tree(Plan):
	def __init__(self, name, height, age, trunk_diameter)
		super().__init__(self, name, height, age)
		self.trunk_diameter = trunk_diameter
	def produce_shade(angle, height)
		return(height * (angle / 160))
	def override(self)
		super().show()
		print(f"Diameter of the tree {self.trunk_diameter}")
class Vegetable(Plant):
	def __init__(self, name, height, age, harvest_season)
		super().__init__(self, name, height, age)
		self.harvest_season = harvest_season
		self.nutritional_atributes = 0
	def grow(self, week):
		super().growth(week)
		self.nutritional_atributes += 1
		return self.height

	def age(self):
		super().age()
		self.nutritional_atributes += 1
	def override(self)
		super().show()

if (__name__ == "__main__"):
	print(f"")
	