#mamipulate image dimensions
from PIL import Image
import sys

if len(sys.argv)!=2:
    sys.exit("usage: python imageResizer.py IMAGE")

path=sys.argv[1]
img=Image.open(path)    
img.thumbnail((80,80))
img.save("small_"+path)
print("Saved small_"+ path,img.size)