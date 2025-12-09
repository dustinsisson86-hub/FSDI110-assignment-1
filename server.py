from flask import Flask

app = Flask(__name__) # instance of the Flask class

# http://127.0.0.1:5000/index route
@app.route("/", methods=["GET"]) 
def index():
    return "Welcome to Flask Framework!" 


# http://127.0.0.1:5000/cohort-62 route
@app.route("/cohort-62", methods=["GET"]) # route decorator to tell Flask what URL should trigger our function
def cohort62():
    students_list = ["Alice", "Bob", "Charlie", "David"] # list of students
    return students_list # response to be sent to the client

# http://127.0.0.1:5000/cohort-100 route
@app.route("/cohort-100", methods=["GET"])
def cohort100():
    students_list = ["Eve", "Frank", "Grace", "Heidi"] # list of students
    return students_list # response to be sent to the client

#http://127.0.0.1:5000/contact route
@app.route("/contact", methods=["GET"])
def contact():
    information = {"email": "dustinsisson86@gmail.com", "phone": "123-456-7890"} # contact information
    return information # response to be sent to the client

#http://127.0.0.1:5000/course-info route
@app.route("/course-info", methods=["GET"])
def course_info():
    course_info = {
       "title": "Introduction to Flask",
       "duration": "4 session",
       "level": "Beginner"
    }
     # course information
    return course_info # response to be sent to the client

#--------COUPONS---------------
coupons = [
    {"_id": 1,'code': 'WELCOME10', 'discount': '10'},
    {"_id": 2,'code': 'SPOOKY25', 'discount': '25'},
    {"_id": 3,'code': 'VIP50', 'discount': '50'}   
]

# #http://127.0.0.1:5000/api/coupons route
@app.route("/api/coupons", methods=["GET"])
def get_coupons():
    return {"coupons": coupons} # return all coupons
   


#http://127.0.0.1:5000/api/coupons/count route
@app.route("/api/coupons/count", methods=["GET"])
def get_coupons_count():
    return {"count": len(coupons)} # returns the count of coupons

if __name__ == "__main__":
    app.run(debug=True) # run the app in debug mode for easier troubleshooting
    # when this file is imported as a module : __name__ will not be "__main__" it will be "server.py"
