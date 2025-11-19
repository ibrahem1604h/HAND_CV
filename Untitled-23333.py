import cv2
import mediapipe

cap=cv2.VideoCapture(0)
hands=mediapipe.solutions.hands
main_hand=hands.Hands( static_image_mode=False,
    max_num_hands=1,
    model_complexity=1,       # زيدها لـ 1 أو 2 لدقة أعلى
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7)
draw=mediapipe.solutions.drawing_utils

def finger(landmarks):
    tipsid=[4,8,12,16,20]
    up=[]
    if landmarks[4][1]>landmarks[3][1]:
        up.append(1)
    else:
        up.append(0)
    
    for id in [8,12,16,20]:
        if landmarks[id][2] < landmarks[id - 2][2]:
            up.append(1)
        else:
            up.append(0)

    return up
        
def landmarks(img):
    landmark_list=[]
    landmark_pos=main_hand.process(img)
    landmark_check=landmark_pos.multi_hand_landmarks
    tipsid=[4,8,12,16,20]
    subset=[]
    fing = ["","",'','',"thumb",'','','',"index",'','','',"middle",'','','',"ring",'','','',"pinky"]
    if landmark_check:
        for hand in landmark_check:
            draw.draw_landmarks(img,hand,hands.HAND_CONNECTIONS)
            for id,mark in enumerate(hand.landmark):
                
                h,w,c=img.shape
                cnterX,cnterY=int(mark.x*w),int(mark.y*h)
                landmark_list.append([id,cnterX,cnterY])
                subset=[item for item in landmark_list if item[0] in tipsid]
            if subset:
                best=min(subset, key=lambda x:x[2])
                up=finger(landmark_list)
                if sum(up)==5:
                    cv2.putText(frame,'HAND',(50,50),5,3,(0,245,255),3)
                else:
                    cv2.putText(frame,fing[best[0]],(59,50),5,3,(0,245,255),3)
                cv2.putText(frame,str(sum(up)),(590,50),5,3,(0,0,255),3)
    return landmark_list

    
    
    
    # if landmarks[tipsid[0]]
    
while True:
    rat,frame =cap.read()
    # rgb_img=cv2.cvtColor(frame,)
    # if landmarks(frame):
        
    # else:
    #     print("hi")
    landmarks(frame)
    
    cv2.imshow("hand",frame)
    if cv2.waitKey(1) & 0xff==ord('q') :
        break
