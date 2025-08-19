from PIL import Image


image = Image.open("monro.jpg")
rgb_image = image.convert("RGB")
 

red, blue, green = rgb_image.split()



parametrs = (30, 0, red.width, red.height)
cropped_red = red.crop(parametrs)


parametrs2 = (15, 0, red.width-15, red.height)
cropped_red2 = red.crop(parametrs2)


image_red = Image.blend(cropped_red, cropped_red2, 0.5)



parametrs3 = (0, 0, blue.width-30, blue.height)
cropped_blue3 = blue.crop(parametrs3)


parametrs4 = (15, 0, blue.width-15, blue.height)
cropped_blue4 = blue.crop(parametrs4)


image_blue = Image.blend(cropped_blue3, cropped_blue4, 0.5)


parametrs5 = (15, 0, green.width-15, green.height)
cropped_green5 = green.crop(parametrs5)

  
image_merge = Image.merge("RGB", (image_red, image_blue, cropped_green5))
image_merge.save("16.jpg")



print(image)
