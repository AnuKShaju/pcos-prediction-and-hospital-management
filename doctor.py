from flask import *
from database import *

doctor=Blueprint("doctor",__name__)

@doctor.route("/docmodule",methods=['get','post'])
def dochome():

    return render_template("docmodule.html")

@doctor.route("/view_patients",methods=['get','post'])
def view_pnt():
    data={}
    print("############################")
    qry="select * from patients p inner join bookings b on p.patient_id=b.patient_id inner join schedule s on b.schedule_id=s.schedule_id  where s.doctor_id='%s'"%(session['d_id'])
    res=select(qry)
    data['view']=res
    return render_template("viewpatient.html",data=data)

@doctor.route("/view_physical_condition",methods=['get','post'])
def view_phy_con():
    id=request.args['id']
    data={}
    qry="select * from physical_conditions  where patient_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("view_physical_condition.html",data=data)

@doctor.route("/history",methods=['get','post'])
def view_history():
    id1=request.args['id']
    data={}
    qry="select * from medical_history where patient_id='%s'"%(id1)
    res=select(qry)
    print(res)
    data['view']=res
    return render_template("view_patient_diseasehistory.html",data=data)

@doctor.route("/add_disease",methods=['get','post'])
def disease():
    id=request.args['id']
    id1=request.args['id1']
    if 'submit' in request.form:
        dname=request.form['dname']
        q="insert into disease values(null,'%s','%s','%s')"%(id1,dname,id)
        insert(q)
    return render_template("adddisease.html")

# @doctor.route("/add_disease",methods=['get','post'])
# def add_disease():
#     data={}
#     qry="select * from disease"
#     res=select(qry)
#     data['view']=res
#     return render_template("adddisease.html",data=data)

@doctor.route("/add_prescription",methods=['get','post'])
def pres():
    id=request.args['id']
    data={}
    qry="select * from medicines"
    res=select(qry)
    data['view']=res
    if 'submit' in request.form:
        med=request.form['med']
        predes=request.form['predes']
        q="insert into medicine_prescriptions values(null,'%s','%s',now(),'%s')"%(id,med,predes)
        insert(q)
        qry3="update bookings set status='consulted' where book_id='%s'"%(id)
        update(qry3)
    return render_template("add_prescription.html",data=data)

# @doctor.route("/add_prescription",methods=['get','post'])
# def add_pres():

#     data={}
#     qry="select * from medicine_prescriptions m INNER JOIN bookings b on m.book_id=b.book_id INNER JOIN schedule s on b.schedule_id=s.schedule_id where s.doctor_id='%s'"%(session['d_id'])
#     res=select(qry)
#     data['view']=res
#     return render_template("add_prescription.html",data=data)

@doctor.route("/add_lab_test",methods=['get','post'])
def add_lab():
    id=request.args['id']
    data={}
    qry="select * from lab_tests"
    res=select(qry)
    data['view']=res
    if 'submit' in request.form:
        tst=request.form['test']
        tpres=request.form['tpres']

        q="insert into test_prescriptions values(null,'%s','%s','%s','pending',now())"%(id,tst,tpres)
        insert(q)
    return render_template("docadd_lab.html",data=data)


@doctor.route("/view_lab_report",methods=['get','post'])
def add_lab_rpt():
    data={}
    qry="select * from test_prescriptions"
    res=select(qry)
    data['view']=res
    return render_template("view_test_report.html",data=data)

@doctor.route("/view_pay",methods=['get','post'])
def doc_pay():
    id=request.args['id']
    data={}
    qry="select * from payments where payment_type='booking' and book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("viewpayment_doc.html",data=data)


@doctor.route('/doctor_chat_patient',methods=['get','post'])
def doctor_chat_patient():
    pid=request.args['pid']
    t="select * from patients where login_id='%s'"%(pid)
    tr=select(t)
    pname=tr[0]['first_name']
    cht={}
    dname=session['dname']
    s="SELECT * FROM chats WHERE sender_id='%s' AND receiver_id='%s' UNION SELECT * FROM chats WHERE sender_id='%s' AND receiver_id='%s' ORDER BY date_time,time"%(session['lid'],pid,pid,session['lid'])
    se=select(s)
    cht['view']=se
    if "submit" in request.form:
        print("#################################################################################################")
        msg=request.form['msg']
        c="insert into chats values(null,'%s','doctor','%s','patient','%s',curdate(),curtime())"%(session['lid'],pid,msg)
        insert(c)
        return redirect(url_for('doctor.doctor_chat_patient',pid=pid))

    return render_template('doctor_chat_patient.html',cht=cht,dname=dname,pname=pname)
