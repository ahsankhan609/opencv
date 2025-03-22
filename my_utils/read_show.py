import cv2 as cv
import os

# Read, resize, and show the image
def read_img(img_name):
    img_path = os.path.join("images", f"{img_name}.jpg")  # Construct full image path

    if not os.path.exists(img_path):  # Check if file exists
        print(f"Error: Image '{img_path}' not found.")
        return  # Exit function if image doesn't exist

    img = cv.imread(img_path)  # Read image

    if img is None:  # If OpenCV fails to read the image
        print(f"Error: Unable to load image '{img_path}'.")
        return

    # Resize image to 650x650 pixels
    img_resized = cv.resize(img, (850, 850))

    # Display the resized image
    cv.imshow('MyImage', img_resized)
    cv.waitKey(0)
    cv.destroyAllWindows()
