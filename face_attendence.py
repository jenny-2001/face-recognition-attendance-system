import face_recognition
import cv2
import pyttsx3
import pandas as pd
from datetime import date
import time
from deepface import DeepFace
import os


day=date.today()
df=pd.read_excel("attendence.xlsx")


def sound(message,voice_type):
    engine=pyttsx3.init()
    engine.setProperty("voice",engine.getProperty("voices")[voice_type].id)
    engine.setProperty("rate",165)
    engine.say(message)
    engine.runAndWait()


video=cv2.VideoCapture(1)


lis=[]
photo=[r"C:\Users\hp\OneDrive\Desktop\Abhishek.jpg","elon.jpg"]
known_face_encod=[face_recognition.face_encodings(face_recognition.load_image_file(i))[0] for i in photo]
known_face_name={"Abhishek":0,"elon":1}
gender={}
unknown=[]


while True:
    ret,frame=video.read()
    frame_copy=frame.copy()
    
    rgb_frame=frame[:,:,::-1]
    img1_loc=face_recognition.face_locations(rgb_frame)
    img1_encod=face_recognition.face_encodings(rgb_frame,img1_loc)
   
    try:
     pre=DeepFace.analyze(frame,actions=["emotion","gender"])
     print(pre)
    except:
        print("")
    
    for (top,right,bottom,left), face_encoding in zip(img1_loc,img1_encod):
        match=face_recognition.compare_faces(known_face_encod,face_encoding)
        print(match)
        name="Unknown"
        if True in match:
            index=match.index(True)
            name=list(known_face_name.keys())[index]
            
            
            if name not in lis and name!="Unknown" and left>200 and top>100:
                df.iloc[known_face_name[name],day.weekday()+1]="y"
                lis.append(name)
                
                gender[name]="hi"
                try:
                    if pre["gender"]=="Man":
                        sound("Good morning sir Welcome to the collage",1)
                    else:
                        sound("Good morning mam Welcome to the collage",0)
                except:
                    pass
                        
                    
        ##if name=="Unknown":
          ##if len(unknown)==0:
            #  unknown.append(*img1_encod)
            
          
          #if face_recognition.compare_faces(unknown[-1],*img1_encod)==:
           #    print("ys")
            #   unknown.append(*img1_encod)
          
          #cv2.imwrite(r"C:\Users\hp\Onedrive\Desktop\phot.png",frame_copy)
          #img=cv2.imread("phot.png")
          
          #pre=DeepFace.analyze(img,actions=["gender"])
          
          
  
          #if  pre["gender"]=="Man":
              #  sound("sir do you want to ",1)
          #else:
               # sound("mam do you want to ",0)
          
      
                    
                
       
                
        print(name)
            
        cv2.rectangle(frame,(left,bottom-35),(right,bottom),(0,0,255),cv2.FILLED)
        cv2.putText(frame,name,(left+6,bottom-6),cv2.FONT_HERSHEY_DUPLEX,1.0,(255,255,255),1)  
        
        try:
            cv2.putText(frame,pre["dominant_emotion"],(left+300,bottom-6),cv2.FONT_HERSHEY_DUPLEX,1.0,(255,255,255),1)
            cv2.putText(frame,pre["gender"],(20,20),cv2.FONT_HERSHEY_DUPLEX,1.0,(255,255,255),1)
        except:
            pass
    cv2.imshow("hh",frame)
    
    if cv2.waitKey(1) & 0xFF==ord("q"):
          break
    
video.release()
cv2.destroyAllWindows()
df.to_excel("attendence.xlsx",index=False)