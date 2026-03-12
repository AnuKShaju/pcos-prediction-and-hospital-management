from flask import *
from database import *

pharmacy=Blueprint("pharmacy",__name__)

@pharmacy.route("/pharmodule",methods=['get','post'])
def pharhome():

    return render_template("pharmodule.html")

@pharmacy.route("/view_details",methods=['get','post'])
def view_details():
    data={}
    qry="select * from medicine_prescriptions m INNER JOIN bookings b on m.book_id=b.book_id INNER JOIN patients p on b.patient_id=p.patient_id INNER JOIN medicines r on m.medicine_id=r.medicine_id where r.pharmacy_id='%s' group by p.patient_id"%(session['phid'])
    res=select(qry)
    data['view']=res
    return render_template("viewpatient_phar.html",data=data)

@pharmacy.route("/viewandmanage_medicine",methods=['get','post'])
def viewmanage():
    id=request.args['id']
    data={}
    qry="select * from medicine_prescriptions p inner join medicines m on m.medicine_id=p.medicine_id where book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("view_medicine_prescription.html",data=data)


@pharmacy.route("/medicine",methods=['get','post'])
def medicinedetail():
    data={}
    qry="select * from medicines"
    res=select(qry)
    data['view']=res

    if "submit" in request.form:
        mname=request.form['mname']
        des=request.form['des']
        available=request.form['available']
        expiry=request.form['expiry']
        rate=request.form['rate']
        q="insert into medicines values(null,'%s','%s','%s','%s','%s','%s')"%(session['phid'],mname,des,available,expiry,rate)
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
            available=request.form['available']
            expiry=request.form['expiry']
            rate=request.form['rate']
            qry3="update medicines set medicine_name='%s',description='%s',available_qty='%s',expiry_date='%s',rate='%s' where medicine_id='%s'"%(mname,des,available,expiry,rate,id)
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

@pharmacy.route("/view_phar_payment",methods=['get','post'])
def view_pay():
    id=request.args['id']
    data={}
    qry="select * from payments where payment_type='pharmacy' AND book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("viewpay_phar.html",data=data)
    