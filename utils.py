from PIL import Image, ImageFilter, ImageOps
import numpy as np
import cv2
import io


def cartoonify_local(pil_img: Image.Image) -> Image.Image:
# convert to OpenCV image
img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

# edge preservation
img_color = cv2.bilateralFilter(img, d=9, sigmaColor=75, sigmaSpace=75)
# convert to grayscale and detect edges
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_blur = cv2.medianBlur(img_gray, 7)
edges = cv2.adaptiveThreshold(img_blur, 255,
cv2.ADAPTIVE_THRESH_MEAN_C,
cv2.THRESH_BINARY, blockSize=9, C=2)
# combine
edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
cartoon = cv2.bitwise_and(img_color, edges_colored)
cartoon_rgb = cv2.cvtColor(cartoon, cv2.COLOR_BGR2RGB)
return Image.fromarray(cartoon_rgb)


# helper to composite into a template with an alpha 'slot' area
def composite_into_template(template: Image.Image, stylized_face: Image.Image, slot_box=None):
"""
template: PIL RGBA image with a transparent region where face should go.
stylized_face: PIL RGB(A)
slot_box: (left, top, right, bottom) in template coords; if None, attempt center.
"""
template = template.convert('RGBA')
face = stylized_face.convert('RGBA')
if slot_box is None:
tw, th = template.size
fw, fh = int(tw*0.35), int(th*0.35)
slot_box = (int(tw*0.33), int(th*0.18), int(tw*0.33+fw), int(th*0.18+fh))
left, top, right, bottom = slot_box
fw = right-left
fh = bottom-top
face = face.resize((fw, fh), Image.LANCZOS)
return out
