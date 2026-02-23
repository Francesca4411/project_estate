from flask import Flask, redirect, render_template, request, url_for
from app.database.models.database_operations import get_estates, get_estate_by_id, add_new_estate, modify_estate, delete_estate_by_id, filter_by_estate


app = Flask(__name__)


@app.route("/")
def home():
    return redirect("/page")

@app.route("/page", methods=["GET"])
def get_estate_list():
    list = get_estates()
    return render_template("home.html", estate_list=list)


@app.route("/estate/<estate_id>")
def get_estate(estate_id):
    estate = get_estate_by_id(estate_id)
    #print(estate.created_at)
    return render_template("estate.html", estate=estate, from_update=False)


@app.route("/add_estate", methods=["POST"])
def add_estate():
    new_estate = request.form.to_dict()
    print(new_estate)
    add_new_estate(new_estate)
    return redirect("/page")

@app.route("/update_estate/<estate_id>", methods=["post"])
def update_estate(estate_id):
    new_estate = request.form.to_dict()
    print(new_estate)
    new_estate["id"] = estate_id
    status = modify_estate(new_estate)
    estate = get_estate_by_id(estate_id)
    if status is False:
        message = {"status": "Property not found!", "class":"alert alert-danger", "role": "alert"}
        return render_template("estate.html", estate=estate, from_update=True, message=message)
    message = {"status": "Property updated successfully!", "class":"alert alert-success", "role": "alert"}
    return render_template("estate.html", estate=estate, from_update=True, message=message)

@app.route("/delete_estate/<estate_id>", methods=["POST"])
def delete_estate(estate_id):
    status = delete_estate_by_id(estate_id)
    if status is False:
        message = {
            "status": ":(",
            "class": "alert alert-danger",
            "role": "alert"
        }
        return redirect("/page")
    message = {
        "status": ":)",
        "class": "alert alert-success",
        "role": "alert"
    }
    return redirect("/page")
    #return "in progress"

@app.route("/filter_estate/<status>", methods = ["GET"])
def filter_estate (status):
    estate_list = filter_by_estate(status)
    return render_template("home.html", estate_list = estate_list)

# @app.route("/login", method = ["POST"])
# def autentificare ():
#     new_user = request.get_json()
#     new_user = request.form.to_dict()
#     add_new_client(new_user)
#     return redirect("/login")