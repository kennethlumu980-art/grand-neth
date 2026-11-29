from PIL import Image
img=Image.open("images.jpg")
print(img.size, img.format, img.mode)
img.thumbnail((400,400))
gray=img.convert("L")
rotated=gray.rotate(90,expand=True  )
rotated.save("rotated_thumbnail.jpg")