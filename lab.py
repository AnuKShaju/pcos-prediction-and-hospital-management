from flask import *
from database import *

lab=Blueprint("lab",__name__)

@lab.route("/labmodule",methods=['get','post'])
def labhome():

    return render_template("labmodule.html")

@lab.route("/manage_lab_test",methods=['get','post'])
def add_lab():
    data={}
    qry="select * from lab_tests"
    res=select(qry)
    data['view']=res

    if "submit" in request.form:
        tname=request.form['tname']
        des=request.form['des']
        rate=request.form['rate']
        q="insert into lab_tests values(null,'%s','%s','%s','%s')"%(session['lb_id'],tname,des,rate)
        insert(q)
        return redirect(url_for("lab.add_lab"))

    if 'action' in request.args:
        action=request.args['action']
        id=request.args['id']

    else:
        action=None
    if action== 'delete':
        qry1="delete from lab_tests where lab_test_id='%s'"%(id)
        delete(qry1)

    if action== 'update':
        qry2="select * from lab_tests where lab_test_id='%s'"%(id)
        re=select(qry2)
        data['vie']=re
    
    if "id" in request.args:
        if 'update' in request.form:
            tname=request.form['tname']
            des=request.form['des']
            rate=request.form['rate']
            qry3="update lab_tests set test_name='%s',description='%s',rate='%s' where lab_test_id='%s'"%(tname,des,rate,id)
            update(qry3)
            return redirect(url_for("lab.add_lab"))
    return render_template("add_lab_test.html",data=data)

# @lab.route("/test_view",methods=['get','post'])
# def viewtst():
#     data={}
#     qry="select * from lab_tests"
#     res=select(qry)
#     data['view']=res
#     return render_template("test_view.html",data=data)

@lab.route("/viewpatient_details",methods=['get','post'])
def view_pnt():
    data={}
    qry="select * from test_prescriptions t INNER JOIN bookings b on t.book_id=b.book_id INNER JOIN patients p on b.patient_id=p.patient_id INNER JOIN lab_tests l on t.lab_test_id=l.lab_test_id where l.lab_id='%s' group by p.patient_id"%(session['lb_id'])
    res=select(qry)
    data['view']=res
    return render_template("viewpatient_details.html",data=data)

@lab.route("/view_pres_test",methods=['get','post'])
def view_lab():
    id=request.args['id']
    data={}
    qry="SELECT * FROM test_prescriptions where book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("view_pres_test.html",data=data)

@lab.route("/post_report",methods=['get','post'])
def post():
    id=request.args['id']
    data={}
    qry="select report_description from test_prescriptions"
    res=select(qry)
    data['view']=res
    
    if 'submit' in request.form:
        rds=request.form['rdes']
        qry3="update test_prescriptions set report_description='%s'where test_pres_id='%s'"%(rds,id)
        update(qry3)
        return redirect(url_for("lab.view_pnt"))
        
    return render_template("add_lab_report.html",data=data)


# @lab.route("/payment",methods=['get','post'])
# def paymentdetail():
#     id=request.args['id']
#     data={}
#     qry="select * from bookings"
#     res=select(qry)
#     data['view']=res
#     if "submit" in request.form:
#          amount=request.form['amount']
#          q="insert into payments values(null,'%s','%s',now(),'lab')"%(id,amount)
#          insert(q)
#     return render_template("add_payment.html")

@lab.route("/view_lab_payment",methods=['get','post'])
def view_pay():
    id=request.args['id']
    data={}
    qry="select * from payments where payment_type='laboratory' AND book_id='%s'"%(id)
    res=select(qry)
    data['view']=res
    return render_template("viewpayment_lab.html",data=data)