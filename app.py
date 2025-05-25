from flask import Flask, render_template, flash, request,session,send_file
import mysql.connector
from werkzeug.utils import secure_filename
import os
app = Flask(__name__)
app.config.from_object(__name__)
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'
import yagmail
@app.route("/")
def homepage():
    return render_template('index.html')
@app.route("/adminlogin")
def AdminLogin():
    return render_template('admin.html')
@app.route("/userfile")
def userfile():
    conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
    cur1 = conn1.cursor()
    cur1.execute("SELECT * FROM file ")
    data = cur1.fetchall()
    # return 'file register successfully'
    # return render_template('order.html', data=data)
    return render_template('userfile.html',data=data)
@app.route("/viewattack")
def viewattack():
    conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
    cur1 = conn1.cursor()
    cur1.execute("SELECT * FROM attacker1")
    data = cur1.fetchall()
    # return 'file register successfully'
    # return render_template('order.html', data=data)
    return render_template('viewattack.html',data=data)
@app.route("/NewUser")
def NewUser():
    return render_template('register.html')
@app.route("/UserLogin")
def UserLogin():
    return render_template('stud.html')
@app.route("/AdminHome")
def AdminHome():
    conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
    cur1 = conn1.cursor()
    cur1.execute("SELECT * FROM regtb ")
    data = cur1.fetchall()
    # return 'file register successfully'
    # return render_template('order.html', data=data)
    return render_template('AdminHome.html', data=data)
@app.route("/rNewUser", methods=['GET', 'POST'])
def rNewUser():
    if request.method == 'POST':
        name1 = request.form['name']
        gender1 = request.form['gender']
        Age = request.form['age']
        email = request.form['email']
        address = request.form['address']
        pnumber = request.form['phone']
        uname = request.form['uname']
        password = request.form['password']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO regtb VALUES ('','" + name1 + "','" + gender1 + "','" + Age + "','" + email + "','" + pnumber + "','" + address + "','" + uname + "','" + password + "','','','','','')")
        conn.commit()
        conn.close()
        # return 'file register successfully'
    return render_template('stud.html')
@app.route("/userlogin", methods=['GET', 'POST'])
def userlogin():
    error = None
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
        cursor = conn.cursor()
        cursor.execute("SELECT * from regtb where UserName='" + username + "' and Password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            data1 = 'Username or Password is wrong'

            return render_template('goback.html', data=data1)
        else:
            conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
            cur1 = conn1.cursor()
            cur1.execute("SELECT * FROM regtb where UserName='"+ session['uname'] +"' ")
            data = cur1.fetchall()
            # return 'file register successfully'
            # return render_template('order.html', data=data)
            return render_template('UserHome.html',data=data)
@app.route("/adminlogin", methods=['GET', 'POST'])
def adminlogin():
    error = None
    if request.method == 'POST':
        username = request.form['uname']
        password = request.form['password']
        session['uname'] = request.form['uname']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
        cursor = conn.cursor()
        cursor.execute("SELECT * from admintb where UserName='" + username + "' and password='" + password + "'")
        data = cursor.fetchone()
        if data is None:
            data1 = 'Username or Password is wrong'
            return render_template('goback.html', data=data1)
        else:
            conn1 = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
            cur1 = conn1.cursor()
            cur1.execute("SELECT * FROM regtb  ")
            data = cur1.fetchall()
            # return 'file register successfully'
            #return render_template('order.html', data=data)
            return render_template('AdminHome.html',data=data)
@app.route("/UserHome")
def UserHome():
    uname = session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
    cur = conn.cursor()
    cur.execute("SELECT * FROM regtb where  UserName= '" + uname + "' ")
    data = cur.fetchall()
    return render_template('UserHome.html', data=data)
@app.route("/fileupload")
def fileupload():
    return render_template('Fileupload.html')
@app.route("/upload1", methods=['GET', 'POST'])
def upload1():
    if request.method == 'POST':
        name = request.form['name']
        details = request.form['details']
        uname = session['uname']
        f = request.files['file']
        f.save(secure_filename(f.filename))
        file_path = secure_filename(f.filename)
        print(file_path)
        size1 = os.path.getsize(file_path)
        print(size1)

        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
        cur = conn.cursor()
        cur.execute("SELECT * FROM file where  filename= '" + f.filename + "' and username='"+uname+"' and size='"+str(size1)+"' ")
        data = cur.fetchone()
        if data is None:
            print("sample")
            f.save(secure_filename(f.filename))
            file_path = secure_filename(f.filename)
            size = os.path.getsize(file_path)
            from tinyec import registry
            import secrets
            curve = registry.get_curve('brainpoolP256r1')

            def compress_point(point):
                return hex(point.x) + hex(point.y % 2)[2:]

            def ecc_calc_encryption_keys(pubKey):
                ciphertextPrivKey = secrets.randbelow(curve.field.n)
                ciphertextPubKey = ciphertextPrivKey * curve.g
                sharedECCKey = pubKey * ciphertextPrivKey
                return (sharedECCKey, ciphertextPubKey)

            def ecc_calc_decryption_key(privKey, ciphertextPubKey):
                sharedECCKey = ciphertextPubKey * privKey
                return sharedECCKey

            privKey = secrets.randbelow(curve.field.n)
            pubKey = privKey * curve.g
            print("private key:", hex(privKey))
            print("public key:", compress_point(pubKey))
            (encryptKey, ciphertextPubKey) = ecc_calc_encryption_keys(pubKey)
            print("ciphertext pubKey:", compress_point(ciphertextPubKey))
            print("encryption key:", compress_point(encryptKey))
            decryptKey = ecc_calc_decryption_key(privKey, ciphertextPubKey)
            print("decryption key:", compress_point(decryptKey))
            import string
            import random
            def id_generator(size=6, chars=string.ascii_uppercase + string.digits):
                return ''.join(random.choice(chars) for _ in range(size))

            key1 = id_generator()

            def id_generator1(size=6, chars=string.ascii_uppercase + string.digits):
                return ''.join(random.choice(chars) for _ in range(size))

            key2 = id_generator1()
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO file VALUES ('','" + name + "','" + details + "','" + uname + "','" + f.filename + "','" + str(
                    size1) + "','" + str(key1) + "','" + str(key2) + "')")
            conn.commit()
            conn.close()
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
            cur = conn.cursor()
            cur.execute("select * from regtb where UserName='" + uname + "'")
            data = cur.fetchone()
            email = data[4]

            mail = 'testsam360@gmail.com';
            password = 'rddwmbynfcbgpywf';
            # list of email_id to send the mail
            li = [email]
            body = "Key---" + key2

            yag = yagmail.SMTP(mail, password)

            for dest in li:
                yag.send(
                    to=dest,
                    subject="File Download Key...!",
                    contents=body,

                )
            print("Mail sent to all...!")
            return 'file register successfully'
        else:
            print("test")
            return "Duplication File"





@app.route("/viewfile")
def viewfile():
    uname = session['uname']
    conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
    cur = conn.cursor()
    cur.execute("SELECT * FROM file where  username= '" + uname + "' ")
    data = cur.fetchall()
    return render_template('viewfile.html',data=data)
@app.route("/dwonload")
def dwonload():
    pid = request.args.get('pid')
    uname = session['uname']
    path=pid
    return send_file(path, as_attachment=True)

@app.route("/dwonload1")
def dwonload1():
    pid = request.args.get('pid')
    session['fid']=pid
    uname = session['uname']
    path=pid
    return render_template('key.html')
@app.route("/fkey", methods=['GET', 'POST'])
def fkey():
    error = None
    if request.method == 'POST':
        filekey = request.form['filekey']
        print(filekey)
        fid = session['fid']
        print(fid)
        uname = session['uname']
        conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
        cursor = conn.cursor()
        cursor.execute("SELECT * from file where id='" + str(fid) + "' and prkey='" + str(filekey) + "'")
        data = cursor.fetchone()
        if data is None:
            import socket
            h_name = socket.gethostname()
            IP_addres = socket.gethostbyname(h_name)
            print("Host Name is:" + h_name)
            print("Computer IP Address is:" + IP_addres)
            import datetime
            date = datetime.datetime.now()
            conn = mysql.connector.connect(user='root', password='', host='localhost', database='1cloud')
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO attacker1 VALUES ('','" + h_name + "','" + IP_addres + "','" + str(date) + "')")
            conn.commit()
            conn.close()
            return "Key invaild"
        else:
            path = data[4]
            return send_file(path, as_attachment=True)
def main():
    app.run(debug=True, use_reloader=True)
if __name__ == '__main__':
    main()