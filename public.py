from flask import *
from database import *

public=Blueprint("public",__name__)

@public.route("/")
def home():
    return render_template("home.html")

@public.route("/login",methods=['post','get'])
def login():
    if "submit" in request.form:
        uname=request.form["uname"]
        pswd=request.form["pass"]
        a="select * from login where username='%s' and password='%s'"%(uname,pswd)
        res=select(a)
        if res:
            session['lid']=res[0]['login_id']

            if res[0]['usertype']=='user':
                
                qry="select * from patients where login_id='%s'"%(session['lid'])
                res1=select(qry)

                session['p_id']=res1[0]['patient_id']
                return redirect(url_for("patient.patienthome"))
            
            elif res[0]['usertype']=='admin':
            
                return redirect(url_for("admin.adminhome"))
            
            elif res[0]['usertype']=='doctor':
                qry="select * from doctors where login_id='%s'"%(session['lid'])
                res1=select(qry)

                session['d_id']=res1[0]['doctor_id']
                session['dname']=res1[0]['first_name']
                return redirect(url_for("doctor.dochome"))
            
            elif res[0]['usertype']=='laboratory':
                qry="select * from laboratory where login_id='%s'"%(session['lid'])
                res1=select(qry)

                session['lb_id']=res1[0]['lab_id']
                return redirect(url_for("lab.labhome"))
            

            elif res[0]['usertype']=='pharmacy':
                qry="select * from pharmacy where login_id='%s'"%(session['lid'])
                res1=select(qry)

                session['phid']=res1[0]['pharmacy_id']
                return redirect(url_for("pharmacy.pharhome"))
            
            


    return render_template("login.html")


@public.route("/patient",methods=['post','get'])
def pat():
    if 'submit' in request.form:
        fname=request.form["fname"]
        lname=request.form["lname"]
        phone=request.form["phone"]
        email=request.form["email"]
        house=request.form["house"]
        place=request.form["place"]
        gender=request.form["gender"]
        blood=request.form["bg"]
        dob=request.form["dob"]
        uname=request.form["uname"]
        pswd=request.form["pass"]
        q="insert into login values(null,'%s','%s','user')"%(uname,pswd)
        res=insert(q)
        w="insert into patients values(null,'%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')"%(res,fname,lname,phone,email,house,place,gender,blood,dob)
        insert(w)
    return render_template("patient.html")