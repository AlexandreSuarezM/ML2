# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_garden_intro.py                                 :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/11/30 12:49:52 by asuarez           #+#    #+#              #
#    Updated: 2026/11/30 15:41:08 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

"""
Display info with print()
store variables 
if condition sas only make it if
the execution is run directly not has 
an import
f in print is f literal allows to format strings as variables in {}
"""

if __name__ == "__main__":
	name = "tulipa"
	height = 30
	age = 6

	print("=== Welcome to My Garden ==")
	print(f"Plant {name}")
	print(f"Height {height}")
	print(f"Age {age}")
	print("=== End of Program ===")