from flask import Flask, render_template, request, session, redirect, url_for, make_response
app=Flask(__name__)
app.secret_key="unaclavesegura"

#inicializamos usuarios
usuarios={}

@app.route("/")
def index():
    if 'usuario' in session:
        return redirect(url_for("inicio"))
    return render_template("index.html")

@app.route("/registro", methods=["GET","POST"])
def registro():
    if request.method=="POST":
        #usuario
        usuario=request.form.get('usuario')
        #contrasena
        contrasena=request.form.get('contrasena')
        color=request.form.get("color")

        usuarios[usuario]={"contrasena":contrasena,"color":color}
        response=make_response(render_template("registro.html", exito=True,
        usuario=usuario, color=color))
        return response
    else:
        response=make_response(render_template("registro.html", exito=False))
    return response

    
@app.route("/login",methods=['GET','POST'])
def login():
    if request.method == "POST":
        #usuario
        usuario=request.form.get('usuario')
        #contrasena
        contrasena=request.form.get('contrasena')

        #validar contrasena de admin
        if usuario =="admin" and contrasena == "12345678":
            session["usuario"]="admin"
            session["color"]="#87CEEB" 
            return redirect(url_for("inicio"))
        #validar otro usuario

        if usuario in usuarios and usuarios[usuario]["contrasena"]==contrasena:
            session["usuario"]=usuario
            session["color"]=usuarios[usuario]["color"]
            return redirect(url_for("inicio"))
        
        response=make_response(render_template('login.html',exito=False,error="usuario o contrasena incorrectos"))
        return response
    return render_template("login.html",exito=None)


@app.route("/inicio")
def inicio():
        if "usuario" not in session:
            return redirect(url_for("login"))
        usuario=session["usuario"]
        color=session["color"]

        response=make_response(render_template("inicio.html", usuario=usuario,color=color))
        return response

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__=="__main__":
    app.run(debug=True)