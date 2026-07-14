import requests
from PIL import Image
from io import BytesIO
from config import HF_API_KEY
API_URL="https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-3-medium-diffusers"
def generate_image(prompt)->Image.Image:
    header={
        "Authorization":f"Bearer {HF_API_KEY}"
    }
    payload={"inputs":prompt}
    try:
        response=requests.post(API_URL,headers=header,json=payload,timeout=30)
        response.raise_for_status()
        if 'image' in response.headers.get('Content-Type',''):
            image=Image.open(BytesIO(response.content))
            return image
        else:
            raise Exception("The response is not an image, might be an error message")
    except requests.exceptions.RequestException as e:
        raise Exception(f"Request error: {e}")
def main():
    print("==Welcome to image generator==")
    print("Type 'exit' to quit the program\n")
    while True:
        prompt=input("Enter the description for the image you want: ").strip()
        if prompt.lower()=="exit":
            print("Goodbye")
            break
        print("Generating Image..........")
        try:
            image=generate_image(prompt)
            image.show()
            save_option=input("Would you like to save the image?(yes/no): ").strip().lower()
            if save_option=='yes':
                file_name=input("enter the file name: ")
                file_name="".join(c for c in file_name if c is c.isalnum or c in ('_',"-")).strip()
                image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png")
            else:
                print("Image not saved.")
        except Exception as e:
            print(f"Error: {e}")
if __name__=="__main__":
    main()