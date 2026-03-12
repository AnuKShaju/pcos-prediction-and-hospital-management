from flask import *
from database import *

admin=Blueprint("admin",__name__)

@admin.route("/admin",methods=['get','post'])
def adminhome():

    return render_template("admin.html")

@admin.route("/doctors",methods=['get','post'])
def doctorhome():
    if "submit" in request.form:
        fname=request.form["fname"]
        lname=request.form["lname"]
        phone=request.form["phone"]
        email=request.form["email"]
        place=request.form["place"]
        qualification=request.form["qual"]
        uname=request.form["uname"]
        pswd=request.form["pass"]
        qr="select * from login where username='%s'"%(uname)
        re=select(qr)
        if re:
            return'''<script>alert("Username Already Exists");window.location='/doctors'</script>'''
        else:

            q="insert into login values(null,'%s','%s','doctor')"%(uname,pswd)
            res=insert(q)
            w="insert into doctors values(null,'%s','%s','%s','%s','%s','%s','%s')"%(res,fname,lname,phone,email,place,qualification)
            insert(w)
    return render_template("doctors.html")


@admin.route("/pharmacy",methods=['get','post'])
def pharmacyhome():
    if "submit" in request.form:
        pname=request.form["pname"]
        phone=request.form["phone"]
        email=request.form["email"]
        uname=request.form["uname"]
        pswd=request.form["pass"]
        qr="select * from login where username='%s'"%(uname)
        re=select(qr)
        if re:
            return'''<script>alert("Username Already Exists");window.location='/pharmacy'</script>'''
        else:
            q="insert into login values(null,'%s','%s','pharmacy')"%(uname,pswd)
            res=insert(q)
            w="insert into pharmacy values(null,'%s','%s','%s','%s')"%(res,pname,phone,email)
            insert(w)
    return render_template("pharmacy.html")


@admin.route("/laboratory",methods=['get','post'])
def laboratoryhome():
    if "submit" in request.form:
        lbname=request.form["fname"]
        phone=request.form["phone"]
        email=request.form["email"]
        uname=request.form["uname"]
        pswd=request.form["pass"]
        qr="select * from login where username='%s'"%(uname)
        re=select(qr)
        if re:
            return'''<script>alert("Username Already Exists");window.location='/laboratory'</script>'''
        else:
            q="insert into login values(null,'%s','%s','laboratory')"%(uname,pswd)
            res=insert(q)
            w="insert into laboratory values(null,'%s','%s','%s','%s')"%(res,lbname,phone,email)
            insert(w)
    return render_template("laboratory.html")


@admin.route("/viewdoctor",methods=['get','post'])
def doctorview():
    data={}
    qry="select * from doctors"
    res=select(qry)
    data['view']=res
    return render_template("doctor_view.html",data=data)

@admin.route("/schedule_doc",methods=['get','post'])
def schedule_doc():
    id=request.args['id']
    data={}
    qry="select * from schedule where doctor_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    if 'submit' in request.form:
            stime=request.form['stime']
            etime=request.form['etime']
            date=request.form['date']
            famt=request.form['famt']
            q="insert into schedule values(null,'%s','%s','%s','%s','%s')"%(stime,etime,date,id,famt)
            insert(q)

            return redirect(url_for("admin.schedule_doc",id=id))

    if 'action' in request.args:
        action=request.args['action']
        id1=request.args['id1']

    else:
        action=None
    if action== 'delete':
        qry1="delete from schedule where schedule_id='%s'"%(id1)
        delete(qry1)   
        return redirect(url_for("admin.schedule_doc",id=id))  
    return render_template("schedule.html",data=data)


@admin.route("/view_patient",methods=['get','post'])
def view_pnt():
    data={}
    qry="select * from patients p LEFT JOIN bookings b on p.patient_id=b.patient_id"
    res=select(qry)
    data['view']=res
    return render_template("admin_patientview.html",data=data)

# @admin.route("/view_payment",methods=['get','post'])
# def view_paymentall():
#     id=request.args['id']
#     data={}
#     qry="select * from payments where book_id='%s'"%(id)
#     res=select(qry)
#     data['view']=res
#     return render_template("viewpayment.html",data=data)

@admin.route("/view_payment",methods=['get','post'])
def view_payall():
    id=request.args['id']
    data={}
    qry="select * from payments where book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("viewpayment.html",data=data)


@admin.route("/view_location",methods=['get','post'])
def view_loc():
    data={}
    qry="select * from patients p inner join location l on p.patient_id=l.patient_id"

    data['view']=select(qry)
    return render_template("view_loc.html",data=data)

@admin.route("/view_details",methods=['get','post'])
def view_details():
    data={}
    qry="select * from medicine_prescriptions m INNER JOIN bookings b on m.book_id=b.book_id INNER JOIN patients p on b.patient_id=p.patient_id INNER JOIN medicines r on m.medicine_id=r.medicine_id where r.pharmacy_id='%s' group by p.patient_id"%(session['lid'])
    res=select(qry)
    data['view']=res
    return render_template("viewpatient_phar.html",data=data)

@admin.route("/viewandmanage_medicine",methods=['get','post'])
def viewmanage():
    id=request.args['id']
    data={}
    qry="select * from medicine_prescriptions p inner join medicines m on m.medicine_id=p.medicine_id where book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("view_medicine_prescription.html",data=data)


@admin.route("/medicine",methods=['get','post'])
def medicinedetail():
    data={}
    qry="select * from medicines"
    res=select(qry)
    data['view']=res

    if "submit" in request.form:
        mname=request.form['mname']
        des=request.form['des']
        # available=request.form['available']
        expiry=request.form['expiry']
        rate=request.form['rate']
        q="insert into medicines values(null,'%s','%s','%s',null,'%s','%s')"%(session['lid'],mname,des,expiry,rate)
        insert(q)
        return redirect(url_for("pharmacy.medicinedetail"))


    if 'action' in request.args:
        action=request.args['action']
        id=request.args['id']

    else:
        action=None
    if action== 'delete':
        qry1="delete from medicines where medicine_id='%s'"%(id)
        delete(qry1)
        return redirect(url_for("pharmacy.medicinedetail"))

    if action== 'update':
        qry2="select * from medicines where medicine_id='%s'"%(id)
        re=select(qry2)
        data['vie']=re
    
    if "id" in request.args:
        if 'update' in request.form:
            mname=request.form['mname']
            des=request.form['des']
            # available=request.form['available']
            expiry=request.form['expiry']
            rate=request.form['rate']
            qry3="update medicines set medicine_name='%s',description='%s',expiry_date='%s',rate='%s' where medicine_id='%s'"%(mname,des,expiry,rate,id)
            update(qry3)
            return redirect(url_for("pharmacy.medicinedetail"))
    return render_template("medicine_details.html",data=data)

# @pharmacy.route("/pay",methods=['get','post'])
# def payment_detail():
#     id=request.args['id']
#     data={}
#     qry="select * from bookings"
#     res=select(qry)
#     data['view']=res
#     if "submit" in request.form:
#          amount=request.form['amount']
#          q="insert into payments values(null,'%s','%s',now(),'pharmacy')"%(id,amount)
#          insert(q)
#     return render_template("add_payment.html")

@admin.route("/view_phar_payment",methods=['get','post'])
def view_pay():
    id=request.args['id']
    data={}
    qry="select * from payments where payment_type='pharmacy' AND book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("viewpay_phar.html",data=data)
    