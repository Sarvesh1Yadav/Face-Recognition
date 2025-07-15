import firebase_admin
from firebase_admin import credentials
from firebase_admin import db

cred = credentials.Certificate("view\serviceAccountKey.json")
firebase_admin.initialize_app(cred,{
    'databaseURL':"https://face-attendence-806de-default-rtdb.firebaseio.com/"
})

ref = db.reference('Students')
data = {
    "cmp010":
        {"Name":"Name-Pranjal Gupta",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP010"
         },
    "cmp017":
        {"Name":"Name-Abhay kabdwal",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP017" 
        },
        "cmp021":
        {"Name":"Name-Kshitij Pandey",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP021"
        },
        "cmp027":
        {"Name":"Name-Sarvesh Yadav",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP027"
        },
        "sta062":
        {"Name":"Name-Jitesh Yadav",
         "Hons_Subject": "Hons-Statistics",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- STA062"
        },
        "cmp001":
        {"Name":"Name-Abhishek Maurya",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP001"
        },
         "cmp020":
        {"Name":"Name-Devansh Singh",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP020"
},
        "cmp013":
        {"Name":"Name-Utkarsh Pandey",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP013"
},
         "cmp006":
        {"Name":"Name-Aryan",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP006"
},
        
         "cmp019":
        {"Name":"Name-Ankit Rao",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP019"
},
        "cmp038":
        {"Name":"Name-Rohit Singh",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP038"
},
        "cmp009":
        {"Name":"Name-Nishant",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP009"
},
        "cmp041":
        {"Name":"Name-Abhijeet Sharma",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP041"
},
        "cmp018":
        {"Name":"Name-Aditya Yadav",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP018"
},
        "cmp026":
        {"Name":"Name-Samman",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP026"
},
        "cmp039":
        {"Name":"Name-Shiv Shankar",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP039"
},
        "cmp030":
        {"Name":"Name-Sonu Verma",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP030"
},
        "cmp016":
        {"Name":"Name-Vikas Yadav",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP016"
},
         "cmp040":
        {"Name":"Name-Pravin Rajbhar",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence":0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP040"
},
         "cmp042":
        {"Name":"Name-Pravin Singh",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP042"
},
         "cmp035":
        {"Name":"Name-Pratham Chaurasia",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP035"
},
         "cmp000":
        {"Name":"Name-Dr. Ansul Verma",
         "Hons_Subject": "Subj-Data Communication",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"ID- 108670"
},
       
         "cmp029":
        {"Name":"Name-Praveen Mishra",
         "Hons_Subject": "Hons-Computer Science",
         "Total_Attendence": 0,
         "Last_Attendence time" : "Last Attend-2024-4-16 00:54:34",
         "exam roll" :"Exam Roll- CMP029"
},
        
}
        
for key,value in data.items():
    ref.child(key).set(value)