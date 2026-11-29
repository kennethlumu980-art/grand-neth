#turns a link into a qr code image saved as qr.png
import qrcode
import sys
if len(sys.argv)!=2:
    sys.exit("Usage: python qrGenerator.py LINK") # LINK is the link to turn into a qr code
image=qrcode.make(sys.argv[1])
image.save("qr.png")
print("QR code saved as qr.png")

# Example links:
# https://www.google.com
# https://www.youtube.com