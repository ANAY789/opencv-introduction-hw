import cv2 
image = cv2.imread('example.jpg')
resized_image_1 = cv2.resize(image,(200,200))
resized_image_2 = cv2.resize(image,(400,400))
resized_image_3 = cv2.resize(image,(600,600))
cv2.imshow("Image 1", resized_image_1)
cv2.imshow("Image 2", resized_image_2)
cv2.imshow("Image 3", resized_image_3)
key = cv2.waitKey(0)
if key == ord('s'):
    cv2.imwrite('resized_1image.jpg', resized_image_1)
    print("image saved as resized_1image.jpg")
elif key == ord('d'):
    cv2.imwrite('resized_2image.jpg', resized_image_2)
    print("image saved as resized_2image.jpg")
elif key == ord('f'):
    cv2.imwrite('resized_3image.jpg', resized_image_3)
    print("image saved as resized_3image.jpg")
else:
    print("image not saved")
cv2.destroyAllWindows()
print(f"processed image dimensions: {resized_image_1.shape}")
print(f"processed image dimensions: {resized_image_2.shape}")
print(f"processed image dimensions: {resized_image_3.shape}")