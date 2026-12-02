# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_data.py                                  :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/30 15:24:52 by asuarez           #+#    #+#              #
#    Updated: 2026/11/30 16:42:34 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'class declaration'
'class is a mutable bject'
'it can be added inherited'
'definitions and variable built on top are mthods'
'declaration goes backwards than C Rose = Plant()'
' def defines a method on the object plat declared has self verbose'
class Plant:
	name = str
	height = int
	age = int

	def show(self):
		print(f"{self.name}: {self.height}cm, {self.age} days old")
		
		

Rose = Plant()
Rose.name = "Rose"
Rose.height = 5
Rose.age = 6
Tulipa = Plant()
Tulipa.name = "Tulipan"
Tulipa.height = 5
Tulipa.age = 6
Weed = Plant()
Weed.name = "Weed"
Weed.height = 5
Weed.age = 1
print("=== Welcome to My Garden ==")
Rose.show()
Tulipa.show()
Weed.show()
print("=== End of Program ===")

