import cv2
import numpy as np


img = np.ones((900, 800, 3), dtype=np.uint8) * 255


def filled_circle(img, center, radius, color, outline_color=(0,0,0), thickness_outline=3):
    cv2.circle(img, center, radius, color, -1, lineType=cv2.LINE_AA)
    if thickness_outline>0:
        cv2.circle(img, center, radius, outline_color, thickness_outline, lineType=cv2.LINE_AA)

# colors in BGR
# blue = (200, 100, 0)
blue = (217,165,4)
white = (255,255,255)
black = (0,0,0)
red = (0,0,255)
yellow = (0,215,255)
dark_yellow = (0,160,200)

#head
head_center = (400, 260)
head_radius = 220
filled_circle(img, head_center, head_radius, blue, outline_color=black, thickness_outline=4)

#face
face_center = (400, 300)
face_radius = 185
filled_circle(img, face_center, face_radius, white, outline_color=black, thickness_outline=3)

#body
body_center = (395, 580)
body_axes = (195, 182)
cv2.ellipse(img, body_center, body_axes, 0, 180, 360, blue, -1, lineType=cv2.LINE_AA)
cv2.ellipse(img, body_center, body_axes, 0, 180, 360, black, lineType=cv2.LINE_AA)
cv2.rectangle(img, (200, 580),  (590, 770), blue, -1)
cv2.rectangle(img, (200, 580),  (590, 770), black)


#belly
belly_center = (400, 560)
belly_axes = (155, 140)
cv2.ellipse(img, belly_center,belly_axes,0,0,360,white,-1,lineType=cv2.LINE_AA)
cv2.ellipse(img, belly_center,belly_axes, 0,0,360, black, 3, lineType=cv2.LINE_AA)


#pocket
cv2.line(img,(290, 545),(511, 545),black,3,lineType=cv2.LINE_AA)
cv2.ellipse(img,  (400, 546), (110,100), 0,180, 0, black, 3)
# Eyes
left_eye_center = (350, 112)
right_eye_center = (450, 112)
eye_r = 50
filled_circle(img, left_eye_center, eye_r, white, outline_color=black, thickness_outline=3)
filled_circle(img, right_eye_center, eye_r, white, outline_color=black, thickness_outline=3)


#left
cv2.circle(img, (376, 122), 14, black, -1, lineType=cv2.LINE_AA)
cv2.circle(img, (376, 122), 2, white, -1, lineType=cv2.LINE_AA)
#Right
cv2.circle(img,  (425, 122), 14, black, -1, lineType=cv2.LINE_AA)
cv2.circle(img,  (425, 122), 2, white, -1, lineType=cv2.LINE_AA)



# Nose
nose_center = (400, 169)
cv2.circle(img, nose_center, 24, red, -1, lineType=cv2.LINE_AA)
cv2.circle(img, (395, 160), 7, white, -1, lineType=cv2.LINE_AA)
cv2.circle(img, nose_center, 24, black, 3, lineType=cv2.LINE_AA)

# Vertical line under nose
cv2.line(img, (400, 195), (400, 363), black, 3, lineType=cv2.LINE_AA)



cv2.line(img,(430, 240),(540, 240),black,3,lineType=cv2.LINE_AA)
cv2.line(img,(367, 240),(250, 240),black,3,lineType=cv2.LINE_AA)

cv2.line(img,(430, 217),(515, 177),black,3,lineType=cv2.LINE_AA)
cv2.line(img,(367, 219),(273, 190),black,3,lineType=cv2.LINE_AA)
cv2.line(img,(430, 265),(544, 289),black,3,lineType=cv2.LINE_AA)
cv2.line(img,(254, 289),(367, 264),black,3,lineType=cv2.LINE_AA)


# smile
cv2.ellipse(img, (400, 270), (140,95), 0,180, 0, black, 3)

# collar
cv2.rectangle(img, (217, 403),  (572, 456), (0,0,255), -1)
cv2.rectangle(img,  (217, 403),  (572, 456), black, 3)

# bell
bell_center = (400,443)
cv2.circle(img, bell_center, 30, yellow, -1)
cv2.circle(img, bell_center, 30, black, 3)
cv2.ellipse(img, (400,435), (18,8), 0, 0, 180, dark_yellow, -1)
cv2.circle(img, (400,453), 6, black, -1)
cv2.line(img, (400,459), (400,469), black, 3)


# hands
cv2.line(img, (183, 580),  (219, 496), blue, 80, lineType=cv2.LINE_AA)
cv2.line(img, (609, 590), (563, 486), blue, 70, lineType=cv2.LINE_AA)


cv2.circle(img, (175, 598), 47, white, -1)
cv2.circle(img, (175, 598), 47, black, 3)

cv2.circle(img,  (611, 592), 49, white, -1)
cv2.circle(img,  (611, 592), 49, black, 3)

# feet
cv2.ellipse(img, (290,780), (120,40), 0, 0, 360, white, -1)
cv2.ellipse(img, (510,780), (120,40), 0, 0, 360, white, -1)
cv2.ellipse(img, (290,780), (120,40), 0, 0, 360, black, 3)
cv2.ellipse(img, (510,780), (120,40), 0, 0, 360, black, 3)
#vertical
cv2.line(img,(400, 728),(401, 775),black,3,lineType=cv2.LINE_AA)
#horizontal
cv2.line(img,(388, 728),(412, 728),black,3,lineType=cv2.LINE_AA)


cv2.putText(img, "Niloy", (630, 400), cv2.FONT_HERSHEY_SCRIPT_COMPLEX, 2, (0, 0, 0), 2, cv2.LINE_AA)


cv2.imshow("image", img)
cv2.waitKey(0)

