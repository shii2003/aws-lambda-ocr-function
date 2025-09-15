import base64
import io
import cv2
import numpy as np
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = "/opt/bin/tesseract"


def preprocess_image(image_bytes):
    pil_image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    cv_image = np.array(pil_image)
    cv_image = cv2.cvtColor(cv_image, cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3, 3), 0)
    thresh = cv2.adaptiveThreshold(
        blur,
        255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        11,
        2
    )
    inverted = cv2.bitwise_not(thresh)
    return inverted


def extract_text(image_np):
    config = "--psm 8 -c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    text = pytesseract.image_to_string(image_np, config=config)
    return "".join(ch for ch in text.upper() if ch.isalnum())


def lambda_handler(event, context):
    import json
    try:
        body = json.loads(event.get("body", "{}"))
        if "captcha" not in body:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Missing captcha"})
            }

        img_bytes = base64.b64decode(body["captcha"].split("base64,")[1])
        processed_img = preprocess_image(img_bytes)
        solution = extract_text(processed_img)

        return {
            "statusCode": 200,
            "body": json.dumps({"solution": solution})
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
