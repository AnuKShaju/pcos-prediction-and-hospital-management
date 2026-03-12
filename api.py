from flask import *
from database import *
import pickle
import numpy as np

api=Blueprint("api",__name__)

reg = pickle.load(open("model.pkl", "rb"))

api=Blueprint("api",__name__)

@api.route("/user_register",methods=['get','post'])
def user_register():
    data={}
    uname=request.args['uname']
    psd=request.args['pwd']
    fname=request.args['fname']
    lname=request.args['lname']
    phone=request.args['phone']
    email=request.args['email']
    hname=request.args['hname']
    place=request.args['place']
    gender=request.args['gender']
    bgroup=request.args['bgroup']
    dob=request.args['dob']

    qry="select * from login where username='%s'"%(uname)
    res1=select(qry)
    if res1:
        data['status']='failed'
    else:
        q="insert into login values(null,'%s','%s','patient')"%(uname,psd)
        res=insert(q)
        w="insert into patients values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(res,fname,lname,phone,email,hname,place,gender,bgroup,dob)
        insert(w)
        data["status"]="success"

    return str(data)


@api.route("/user_login",methods=['get','post'])
def user_login():
    data={}
    uname=request.args['uname']
    psd=request.args['pwd']
    a="select * from login where username='%s' and password='%s'"%(uname,psd)
    res=select(a)

    if res:
        
     data["status"]="success"
     data['data']=res
   
    return str(data)

@api.route("/perioddetails",methods=['get','post'])
def perioddetail():
    data={}
    detail=request.args['details']
    date=request.args['date']
    lid=request.args['lid']
    w="insert into period_details values(null,(select patient_id from patients where login_id='%s'),'%s','%s')"%(lid,detail,date)
    insert(w)
    data["status"]="success"

    return str(data)

@api.route("/view_pdetails",methods=['get','post'])
def viewdetail():
    data={}
    lid=request.args['lid']
    qry="select * from period_details where patient_id=(select patient_id from patients where login_id='%s')"%(lid)
    res=select(qry)

    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)

@api.route("/view_adoc",methods=['get','post'])
def viewadoc():
    data={}
    qry="select * from doctors"
    res=select(qry)

    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)

@api.route("/view_aschedule",methods=['get','post'])
def viewashedule():
    data={}
    did=request.args['did']
    qry="select * from schedule where doctor_id='%s'"%(did)
    res=select(qry)

    print(res,"/////////////////////")

    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'
    data['method']='view'

    return str(data)

@api.route("/view_abook",methods=['get','post'])
def abook():
    data={}
    sid=request.args['sid']
    lid=request.args['lid']
    q="select count(*) from bookings where schedule_id=%s"%(sid)
    res=select(q)
    print(res)
    if(int(res[0]['count(*)'])<10): 
        w="insert into bookings values(null,'%s',(select patient_id from patients where login_id='%s'),now(),'pending')"%(sid,lid)
        insert(w)
        data["status"]="success"
    else:
        data['status']='failed'
    data['method']='booking'

    return str(data)

@api.route("/view_abooking",methods=['get','post'])
def abooking():
    data={}
    lid=request.args['lid']
    qry="select * from bookings b inner join schedule s on b.schedule_id=s.schedule_id inner join doctors d on s.doctor_id=d.doctor_id where patient_id=(select patient_id from patients where login_id='%s')"%(lid)
    res=select(qry)


    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)

@api.route("/view_amedpres",methods=['get','post'])
def amedpres():
    data={}
    lid=request.args['lid']
    print("_____________ghjk")
    qry="select * from bookings b inner join medicine_prescriptions m on b.book_id=m.book_id where patient_id=(select patient_id from patients where login_id='%s')"%(lid)
    res=select(qry)


    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)


@api.route("/view_alabpres",methods=['get','post'])
def alabpres():
    data={}
    lid=request.args['lid']
    qry="select * from bookings b inner join test_prescriptions t on b.book_id=t.book_id where patient_id=(select patient_id from patients where login_id='%s')"%(lid)
    res=select(qry)


    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)

@api.route("/view_amedhis",methods=['get','post'])
def viewhistory():
    data={}
    lid=request.args['lid']
    qry="select * from medical_history where patient_id=(select patient_id from patients where login_id='%s')"%(lid)
    res=select(qry)


    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)

@api.route('/chat',methods=['get','post'])
def chat():
    data={}
    
    chat=request.args['chat']
    receiver_id=request.args['receiver_id']
    sender_id=request.args['sender_id']
    
    print(sender_id,'/////////////////////////////////////////////////')
    
    
    qry="insert into chats values(null,'%s','patient','%s','doctor','%s',curdate(),curtime())"%(sender_id,receiver_id,chat)
    res=insert(qry)
    if res:
        data['status']="success"
        
        data['method']="done"
    else:
        data['status']="failed"
        data['method']="done"
    return str(data)


@api.route('/viewchat')
def viewchat():
    user_id=request.args['sender_id']
    receiver_id=request.args['receiver_id']

    
    data={}


    f="SELECT * FROM chats WHERE sender_id='%s' AND receiver_id='%s' UNION SELECT * FROM chats WHERE sender_id='%s' AND receiver_id='%s' ORDER BY date_time,time"%(user_id,receiver_id,receiver_id,user_id)
    rg=select(f)
    if rg:
        data['status']="success"
        data['data']=rg
        data['method']="view"
    else:
        data['status']="failed"
        data['method']="view"
    
    return str(data)

@api.route("/general_test")
def home():
    data={}
    id=request.args['id']
    data1 = float(request.args["a"])
    data2 = float(request.args["b"])
    data3 = float(request.args["c"])
    data4 = float(request.args["d"])
    d5 = float(request.args["e"])
    d6 = float(request.args["f"])
    d7 = float(request.args["g"])
    d8 = float(request.args["h"])
    d9 = float(request.args["i"])
    d10 = float(request.args["j"])
    d11 = float(request.args["k"])
    d12 = float(request.args["l"])
    d13 = float(request.args["m"])
    d14 = float(request.args["n"])
    d15 = float(request.args["o"])
    d16 = float(request.args["p"])
    d17 = float(request.args["q"])
    d18 = float(request.args["r"])
    d19 = float(request.args["s"])
    d20 = float(request.args["t"])
    d21 = float(request.args["u"])
    d22 = float(request.args["v"])
    d23 = float(request.args["w"])
    d24 = float(request.args["x"])
    d25= float(request.args["y"])
    d26 = float(request.args["z"])
    d27 = float(request.args["za"])
   
   

    arr = np.array(
        [
            [
                data1,
                data2,
                data3,
                data4,
                d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,
                d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27
                            ]
        ]
    )
    pred = reg.predict(arr)
    print(pred)
    if pred:
        if pred == 1:
            data['status']='success'
            data['data']='yes'
            qry="insert into medical_history values(null,(select patient_id from patients where login_id='%s'),'PCOD detected',curdate())"%(id)
            insert(qry)
        else:
            data['status']='success'
            data['data']='no'
    else:
        data['status']='success'
        data['data']='no'
    return str(data)

reg1 = pickle.load(open("model1.pkl", "rb"))

@api.route("/professional_test")
def hom():
    id=request.args['id']
    data={}
    data1 = float(request.args["a1"])
    data2 = float(request.args["b"])
    data3 = float(request.args["c"])
    data4 = float(request.args["d"])
    d5 = float(request.args["e"])
    d6 = float(request.args["f"])
    d7 = float(request.args["g"])
    d8 = float(request.args["h"])
    d9 = float(request.args["i"])
    d10 = float(request.args["j"])
    d11 = float(request.args["k"])
    d12 = float(request.args["l"])
    d13 = float(request.args["m"])
    d14 = float(request.args["n"])
    d15 = float(request.args["o"])
    d16 = float(request.args["p"])
    d17 = float(request.args["q"])
    d18 = float(request.args["r"])
    d19 = float(request.args["s"])
    d20 = float(request.args["t"])
    d21 = float(request.args["u"])
    d22 = float(request.args["v"])
    d23 = float(request.args["w"])
    d24 = float(request.args["x"])
    d25= float(request.args["y"])
    d26 = float(request.args["z"])
    d27 = float(request.args["za"])
    d28 = float(request.args["zb"])
    d29 = float(request.args["zc"])
    d30 = float(request.args["zd"])
    d31 = float(request.args["ze"])
    d32 = float(request.args["zf"])
    d33 = float(request.args["zg"])
    d34 = float(request.args["zh"])
    d35 = float(request.args["zi"])
    d36 = float(request.args["zj"])
    d37 = float(request.args["zk"])
    print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
   

    arr = np.array(
        [
            [
                data1,
                data2,
                data3,
                data4,
                d5,d6,d7,d8,d9,d10,d11,d12,d13,d14,d15,d16,
                d17,d18,d19,d20,d21,d22,d23,d24,d25,d26,d27,
                d28,d29,d30,d31,d32,d33,d34,d35,d36,d37
                            ]
        ]
    )
    pred1 = reg1.predict(arr)
    print(pred1,"?????????????????????")
    
    data['status']='success'
    if pred1 == 1:       
        data['data']='yes'
        qry="insert into medical_history values(null,(select patient_id from patients where login_id='%s'),'PCOD detected',curdate())"%(id)
        insert(qry)
    elif pred1 == 0:         
        data['data']='no'
    data['method']='test'  
    return str(data)

@api.route("/view_emergency",methods=['get','post'])
def viewemergency():
    data={}
    lid=request.args['lid']
    lat=request.args['lat']
    lon=request.args['lon']
    qry="insert into location values(null,(select patient_id from patients where login_id='%s'),'%s','%s')"%(lid,lon,lat)
    res=insert(qry)


    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'


    return str(data)


@api.route("/phy_cond",methods=['get','post'])
def phycond():
    data={}
    lid=request.args['lid']
    bp=request.args['blood_pressure']
    sg=request.args['sugar']
    ch=request.args['cholesterole']
    hgt=request.args['height']
    wgt=request.args['weight']
    qry="insert into physical_conditions values(null,(select patient_id from patients where login_id='%s'),'%s','%s','%s','%s','%s',curdate())"%(lid,bp,sg,ch,hgt,wgt)
    res=insert(qry)
    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'

    return str(data)

@api.route("/m_pay",methods=['get','post'])
def mpay():
    data={}
    bid=request.args['bid']
    amt=request.args['amount']
    qry="insert into payments values(null,'%s','%s',now(),'pharmacy')"%(bid,amt)
    res=insert(qry)
    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'

    return str(data)

@api.route("/l_pay",methods=['get','post'])
def lpay():
    data={}
    bid=request.args['bid']
    amt=request.args['amount']
    qry="insert into payments values(null,'%s','%s',now(),'laboratory')"%(bid,amt)
    res=insert(qry)
    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'

    return str(data)

@api.route("/b_pay",methods=['get','post'])
def bpay():
    data={}
    bid=request.args['bid']
    print(bid)
    amt=request.args['amount']
    qry="insert into payments values(null,'%s','%s',now(),'booking')"%(bid,amt)
    res=insert(qry)
    if res:
        data['data']=res
        data["status"]="success"
    else:
        data['status']='failed'

    return str(data)

@api.route("/calculatebmi")
def calculatebmi():
    data={}
    height=request.args['height']
    weight=request.args['weight']
    height_m = int(height) / 100
    bmi = int(weight) / (height_m ** 2)
    formatted_bmi = "{:.2f}".format(bmi)
    if formatted_bmi:
        data['status']='success'
        data['data']=formatted_bmi
    else:
        data['status']='failed'
    data['method']='bmi'
    return str(data)

@api.route("/calfsh")
def calfsh():
    data={}
    lh=request.args['lh']
    fsh=request.args['fsh']
    lh = int(lh)
    fshlh = int(fsh) / (lh)
    formatted_lh = "{:.2f}".format(fshlh)
    if formatted_lh:
        data['status']='success'
        data['data']=formatted_lh
    else:
        data['status']='failed'
    data['method']='fshlh'
    return str(data)

@api.route("/calhip")
def calhip():
    data={}
    waist=request.args['waist']
    hip=request.args['hip']
    waist = int(waist)
    hw = waist / int(hip)
    formatted_hip = "{:.2f}".format(hw)
    if formatted_hip:
        data['status']='success'
        data['data']=formatted_hip
    else:
        data['status']='failed'
    data['method']='hw'
    return str(data)
    
