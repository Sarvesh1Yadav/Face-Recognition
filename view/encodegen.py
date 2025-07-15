import cv2
import face_recognition
import pickle
import os
import firebase_admin
from firebase_admin import credentials
from firebase_admin import db
from firebase_admin import storage

cred = credentials.Certificate("view\serviceAccountKey.json")
firebase_admin.initialize_app(cred,{
    'databaseURL':"https://face-attendence-806de-default-rtdb.firebaseio.com/",
    'storageBucket' : "face-attendence-806de.appspot.com"
})


#Importing student images

folderpath = 'images'
pathlist=os.listdir(folderpath)
# print(pathlist)
imglist = []
studentids = []
for path in pathlist:
    imglist.append(cv2.imread(os.path.join(folderpath,path)))
    studentids.append(os.path.splitext(path)[0])
    
    fileName = f'{folderpath}/{path}'
    bucket = storage.bucket()
    blob = bucket.blob(fileName)
    blob.upload_from_filename(fileName)
    # print(os.path.splitext(path)[0])
    # print(path)
print(studentids)

def findenc(imageslist):
    encodelist=[]
    for img in imageslist:
        img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
        encode = face_recognition.face_encodings(img)[0]
        encodelist.append(encode)
    return encodelist
print("Encoding started..")
encodelistknown = findenc(imglist)
encodelistknownwithids = [encodelistknown,studentids]
print("Encoding completed")

file = open("Encodefile.p",'wb')
pickle.dump(encodelistknownwithids,file)
file.close()
print("File saved")

