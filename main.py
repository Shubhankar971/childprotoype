from fastapi import FastAPI, File, UploadFile, Form
pil = Image.open(io.BytesIO(data)).convert('RGB')


# detect faces using face_recognition
arr = np.array(pil)
face_locations = face_recognition.face_locations(arr)
if not face_locations:
    
# fallback: use whole image
face_crop = pil

else:
# pick the largest face
areas = [(b-a)*(r-l) for (t,r,b,l) in face_locations]
idx = int(np.argmax(areas))
top,right,bottom,left = face_locations[idx]
face_crop = pil.crop((left, top, right, bottom))

    
stylized = None
    

if mode == 'replicate' and REPLICATE_TOKEN:

# Example of calling Replicate: create a prompt and pass the face image
# Replace model/version with your chosen Replicate model that accepts image conditioning
replicate_model = 'stability-ai/stable-diffusion-xl' # placeholder
headers = {'Authorization': f'Token {REPLICATE_TOKEN}'}
# Simple example: upload the face image to a multipart and request a prediction
files = {'file': ('face.png', io.BytesIO(data))}
# NOTE: The exact API call depends on the replicate model you use. This is illustrative.
r = requests.post('https://api.replicate.com/v1/predictions', headers=headers, json={
'version': 'placeholder',
'input': {'image': 'data:image/png;base64,PLACEHOLDER', 'prompt':'illustrated portrait, cute child character, flat colors'}
})
if r.status_code == 201:
res = r.json()
# you would poll prediction status and fetch output image url
# for brevity, fallback to local if replicate flow isn't available
stylized = cartoonify_local(face_crop)
else:
stylized = cartoonify_local(face_crop)


# load template file (packaged in backend/templates)
tpl_path = os.path.join(os.path.dirname(__file__), 'templates', f'{template}.png')
if not os.path.exists(tpl_path):
# create a blank template if missing
tpl = Image.new('RGBA', (1024,1024), (255,255,255,255))
else:
tpl = Image.open(tpl_path).convert('RGBA')


final = composite_into_template(tpl, stylized)
buf = io.BytesIO()
final.save(buf, format='PNG')
buf.seek(0)
return StreamingResponse(buf, media_type='image/png')



if __name__ == '__main__':
    {
import uvicorn
uvicorn.run(app, host='0.0.0.0', port=int(os.environ.get('PORT',8000)))
}
