# **************************************************************************** #
#                                                                              #
#                                                         :::      ::::::::    #
#    ft_custom_errors.py                                :+:      :+:    :+:    #
#                                                     +:+ +:+         +:+      #
#    By: asuarez <asuarez@student.42.fr>            +#+  +:+       +#+         #
#                                                 +#+#+#+#+#+   +#+            #
#    Created: 2026/12/02 19:44:04 by asuarez           #+#    #+#              #
#    Updated: 2026/12/02 20:11:22 by asuarez          ###   ########.fr        #
#                                                                              #
# **************************************************************************** #

'How to create Errors'
'class requires something thats why we pass'
'We get the inheritance rfom exception class'
'define a new one and thats it '
'cannot add a method Exception.garden has a error tho'
'buildint classes dont act has the classes we use'
'of we use the fatehr super init from eeror to take the existing error'
'Str = None means if non defned its none'
'Custom errors when the error comes from a non code but more of a situaion'
'that explains what is happenig lets say i need some fuel to be abov e50%'
'make a custom  that detects if it goes below instead of jugling with numbers'
'same rule of except catching all errrors build in'
'the object will stop further objects so the fathers stops the kids and etc'
'super(). <- absorvs all priors'

class GardenError(Exception):
	def  __init__(self, str = None):
		if str is not None:
			super().__init__(str)
		else:
			super().__init__("GardenError")
class PlantError(GardenError):
	passs
class WaterError(GardenError):
	pass

if __name__ == "__main__":
	try:
		raise GardenError
	except GardenError as e:
		print("",e)
	try:
		raise PlantError
	except PlantError as e:
		print("",e)
	try:
		raise WaterError
	except WaterError  as e:
		print("",e)
	print("Runing")