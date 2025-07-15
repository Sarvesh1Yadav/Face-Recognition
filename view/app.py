from flask import Flask, render_template, request, jsonify
import cv2
import os
import pickle
import face_recognition
import numpy as np
import cvzone
import firebase_admin
from firebase_admin import credentials
from firebase_admin import db
from firebase_admin import storage
from datetime import datetime

app = Flask(__name__, static_url_path='/static')



@app.route('/')
def index():
    return render_template('index.html')

@app.route('/markattendance', methods=['POST'])
def mark_attendance():
    cred = credentials.Certificate("view\serviceAccountKey.json")
    firebase_admin.initialize_app(cred,{
        'databaseURL':"https://face-attendence-806de-default-rtdb.firebaseio.com/",
        'storageBucket' : "face-attendence-806de.appspot.com"
    })
    bucket =  storage.bucket()
    cap=cv2.VideoCapture(0)
    cap.set(3,404)
    cap.set(4,500)
    imgbackground=cv2.imread('resources/bkgrnd.png')
    imga=cv2.imread('resources/icon.png')
    img_resized1 = cv2.resize(imga, (128, 128))
    confidence_threshold = 0.5

    #Importing mode images into list

    foldermodepath = 'resources/Mode'
    modepathlist=os.listdir(foldermodepath)
    imgmodelist=[]
    for path in modepathlist:
        # imgmodelist.append(cv2.imread(os.path.join(foldermodepath,path)))
        # # print(len(imgmodelist))
        img = cv2.imread(os.path.join(foldermodepath, path))
        img_resized = cv2.resize(img, (453, 340))
        imgmodelist.append(img_resized)
        
    # Load the encoding file

    
    file = open('Encodefile.p','rb')
    encodelistknownwithids = pickle.load(file) 
    file.close()
    encodelistknown,studentids = encodelistknownwithids
    # print(studentids)
    print("Encode file loaded")

    modetype = 0
    counter = 0
    id = -1
    imgstudent = []

    while True:
        success, img=cap.read()
        imgS = cv2.resize(img,(0,0),None,0.25,0.25)
        imgS = cv2.cvtColor(imgS,cv2.COLOR_BGR2RGB)
        facecurframe = face_recognition.face_locations(imgS)
        encodecurframe = face_recognition.face_encodings(imgS,  facecurframe)
        
        img_resized = cv2.resize(img, (500, 404))
        imgbackground[0:404,0:500]=img_resized
        imgbackground[35:35+340, 530:530+453] = imgmodelist[modetype] 
    
    

        
        if facecurframe:
            for encodeface,faceloc in zip(encodecurframe,facecurframe):
                matches = face_recognition.compare_faces(encodelistknown,encodeface)
                facedis = face_recognition.face_distance(encodelistknown,encodeface)
                # print("Matches",matches)
                # print("Facedis",facedis)
                matchindex = np.argmin( facedis)
                # print("match index= ", matchindex)
                
                if matches[matchindex] and facedis[matchindex] <= confidence_threshold:
                    # print("Known face is detected")
                    # print(studentids[matchindex])
                    y1,x2,y2,x1 = faceloc
                    y1,x2,y2,x1 = y1*4, x2*4, y2*4, x1*4
                    bbox = x1-70,y1-60, x2-x1, y2-y1
                    imgbackground = cvzone.cornerRect(imgbackground,bbox, rt=0)
                    id = studentids[matchindex]
                    if counter == 0:
                        cvzone.putTextRect(imgbackground,"Loading",(175,320))
                        cv2.imshow("Face attendance",imgbackground)
                        cv2.waitKey(1)
                        counter = 1
                        modetype = 1
                else:
                    id = -1 
                    cv2.putText(imgbackground, "Person not found", (550, 350), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
            if id == -1:
                cv2.putText(imgbackground, "Person not found", (550, 350), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
                    
            if counter!= 0:
                
                if counter== 1:
                # Get the data
                    
                    studentinfo = db.reference(f'Students/{id}').get()
                    print(studentinfo)
                
                # Get the image from the storage
                    blob = bucket.get_blob(f'images/{id}.png')
                    array = np.frombuffer(blob.download_as_string(),np.uint8)
                    imgstudent = cv2.imdecode(array,cv2.COLOR_BGRA2BGR)
                
                    
            
                    # Update the data of attendance
                    
                    datetimeobject = datetime.strptime(studentinfo['Last_Attendence time'],"Last Attend-%Y-%m-%d %H:%M:%S")
                    secelapsed = (datetime.now()-datetimeobject).total_seconds()
                    print(secelapsed)
                    if secelapsed>30:
                        ref = db.reference(f'Students/{id}')
                        studentinfo['Total_Attendence']+=1
                        ref.child('Total_Attendence').set(studentinfo['Total_Attendence'])
                        ref.child('Last_Attendence time').set(datetime.now().strftime("Last Attend-%Y-%m-%d %H:%M:%S"))   
                    else:
                        modetype = 3
                        counter = 0
                        imgbackground[35:35+340, 530:530+453] = imgmodelist[modetype]
                    
                if modetype != 3:
                    if 10<counter<20:   
                        modetype = 2
                        
                    imgbackground[35:35+340, 530:530+453] = imgmodelist[modetype] 
                        
                    if counter<=10:   
                        imgbackground[40:40+128,550:550+128] = img_resized1
                        cv2.putText(imgbackground,str(studentinfo['Total_Attendence']),(590,90),cv2.FONT_HERSHEY_COMPLEX,1,(0,0,255),2)
                        
                        cv2.putText(imgbackground,str(studentinfo['Name']),(540,250),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),2)
                        
                        cv2.putText(imgbackground,str(studentinfo['Hons_Subject']),(540,290),cv2.FONT_HERSHEY_COMPLEX,1,(255,255,255),2)
                        cv2.putText(imgbackground,str(studentinfo['Last_Attendence time']),(540,330),cv2.FONT_HERSHEY_COMPLEX,0.75,(255,255,255),2)
                        cv2.putText(imgbackground,str(studentinfo['exam roll']),(540,360),cv2.FONT_HERSHEY_COMPLEX,0.75,(255,255,255),2)
                        imgstudent_resized = cv2.resize(imgstudent, (190, 170))
                        imgbackground[40:40+170,700:700+190] = imgstudent_resized
                    
                    
                    counter+=1
                    if counter>=20:
                        counter = 0
                        modetype = 0
                        studentinfo = []
                        imgstudent = []
                        imgbackground[35:35+340, 530:530+453] = imgmodelist[modetype] 
            
                    
        else:
            modetype = 0
            counter=0
            
    
                    
        cv2.imshow("Face attendance",imgbackground)
        cv2.waitKey(1)


if __name__ == '__main__':
    app.run(debug=True)
