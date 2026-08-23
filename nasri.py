
from flask import Flask, render_template, request, redirect
app = Flask(__name__)

# Recive http request  https://www.facebook.com/
# If the server cannot find the requested route it will return error 404
# localhost 
@app.route("/")
def homepage():
    return render_template('index.html' , num = 1000 , myname= "DinaAslan")

#Get
@app.route("/login")
def login():
    return render_template('login.html')

#Post
@app.route("/loginpostrequest", methods = ['POST'])
def Login_post_request(): 
    #here 
    
    username = request.form['username']
    password = request.form['password']
    #Backend
    
    print(username)
    print(password)
    
    #return render_template("index.html")
    return redirect('/')  #redirect will take route, render will take hml page
#Get
@app.route("/signup")
def signup():
    return render_template('signup.html')

#Post
@app.route("/signuppostrequest" , methods = ['POST'])
def signup_post_request():
    
    firstname = request.form['firstname']
    lastname = request.form['lastname']
    email = request.form['email']
    print(firstname)
    print(lastname)
    #return render_template("index.html")
    return redirect('/')


@app.route("/hello/<name>")
def hello(name):
    print(name)
    return render_template('hello.html')
#create pie (fill pie name, and description) - Group 1


#Edit pie (fill pie name, and description) - Group 2


# View all pies - Group 3


# Contac us or abour us - get request only  - Group 4

def Dina_test():
    return render_template("index.html")
    
if __name__ == "__main__":
    app.run(debug=True)