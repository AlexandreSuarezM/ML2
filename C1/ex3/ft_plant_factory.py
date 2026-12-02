# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_plant_factory.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/30 17:11:13 by asuarez           #+#    #+#              #
#    Updated: 2026/11/30 17:23:55 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'using init as a generation'
class Plant():
	def __init__(self, name, height, age):
		self.name = name
		self.height = height
		self.age = age

if (__name__ == "__main__"):
	print("=== Plant Factory Output ===")
	Plants = []
	Plants.append(Plant("Rose", 1, 2))
	Plants.append(Plant("Tulipa", 13, 42))
	Plants.append(Plant("Silvestre", 11, 22))
	Plants.append(Plant("Stalone", 13, 32))
	Plants.append(Plant("Margarita", 11, 12))

	for i in Plants:
		print(f"Created: {i.name}: {i.height}cm, {i.age} days old")